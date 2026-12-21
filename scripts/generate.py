#!/usr/bin/env python3
"""Daily 73 — günlük amatör telsiz ve uzay havası günlüğü.

Veri kaynakları (her ikisi de ücretsiz ve açık):
  * NOAA SWPC WWV raporu  -> https://services.swpc.noaa.gov/text/wwv.txt
  * hamqsl.com (N0NBH)    -> https://www.hamqsl.com/solarxml.php

Her çalıştırmada:
  * logs/YYYY-MM-DD.md  dosyasını yazar (günlük rapor)
  * README.md içindeki AUTO bloğunu son rapor + arşiv bağlantılarıyla günceller

Yalnızca Python standart kütüphanesi kullanılır. Bir kaynak erişilemezse
diğerinden devam eder; ikisi de düşerse hata vermeden çıkar (workflow patlamaz).
"""

from __future__ import annotations

import datetime as dt
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGS = ROOT / "logs"
README = ROOT / "README.md"

WWV_URL = "https://services.swpc.noaa.gov/text/wwv.txt"
HAMQSL_URL = "https://www.hamqsl.com/solarxml.php"
UA = "daily-73/1.0 (+https://github.com/cengi7/daily-73)"

BAND_TR = {"Good": "İyi", "Fair": "Orta", "Poor": "Zayıf", "Band Closed": "Bant kapalı"}
VHF_TR = {
    "vhf-aurora": "VHF Aurora",
    "E-Skip": "E-Skip (Sporadik E)",
}

ARCHIVE_DAYS = 21


def clean(value: str | None) -> str:
    return re.sub(r"\s+", " ", value or "").strip()


def fetch(url: str, timeout: int = 25) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


# --------------------------------------------------------------------------- #
# Kaynak 1: NOAA SWPC WWV (Geophysical Alert Message)
# --------------------------------------------------------------------------- #
def parse_wwv(text: str) -> dict:
    d: dict = {"commentary": []}
    m = re.search(r"Solar flux\s+(\d+)\s+and estimated planetary A-index\s+(\d+)", text)
    if m:
        d["sfi"], d["a"] = m.group(1), m.group(2)
    m = re.search(r"K-index at \d+\s*UTC on \d+\s+\w+\s+was\s+([\d.]+)", text)
    if m:
        d["k"] = m.group(1).rstrip(".")
    m = re.search(r":Issued:\s*(.+)", text)
    if m:
        d["issued"] = clean(m.group(1))

    keys = (
        "No space weather storms",
        "Space weather for the next",
        "Geomagnetic storms",
        "Radio blackouts",
        "Solar radiation storms",
        "probabilities",
    )
    seen: list[str] = []
    for raw in text.splitlines():
        line = clean(raw)
        if not line or line.startswith(("#", ":")):
            continue
        if any(k.lower() in line.lower() for k in keys) and line not in seen:
            seen.append(line)
    d["commentary"] = seen[:6]
    return d


# --------------------------------------------------------------------------- #
# Kaynak 2: hamqsl.com (N0NBH) solar XML
# --------------------------------------------------------------------------- #
def parse_hamqsl(text: str) -> dict:
    root = ET.fromstring(text)
    sd = root.find("solardata")
    if sd is None:
        raise ValueError("solardata bulunamadi")

    def g(tag: str) -> str:
        el = sd.find(tag)
        return clean(el.text) if el is not None else ""

    d = {
        "updated": g("updated"),
        "sfi": g("solarflux"),
        "a": g("aindex"),
        "k": g("kindex"),
        "xray": g("xray"),
        "sunspots": g("sunspots"),
        "solarwind": g("solarwind"),
        "bz": g("magneticfield"),
        "geomag": g("geomagfield"),
        "noise": g("signalnoise"),
        "bands": [],
        "vhf": [],
    }
    for b in sd.findall("./calculatedconditions/band"):
        d["bands"].append((b.get("name", ""), b.get("time", ""), clean(b.text)))
    for p in sd.findall("./calculatedvhfconditions/phenomenon"):
        d["vhf"].append((p.get("name", ""), p.get("location", ""), clean(p.text)))
    return d


# --------------------------------------------------------------------------- #
# Yorum (kural tabanlı, şeffaf)
# --------------------------------------------------------------------------- #
def interpret(sfi_raw: str, k_raw: str) -> list[str]:
    notes: list[str] = []
    try:
        sfi = int(float(sfi_raw))
        if sfi >= 150:
            notes.append(f"SFI {sfi} — yüksek aktivite; 10–12 m ve 15 m HF'de açılımlar güçlü olabilir.")
        elif sfi >= 100:
            notes.append(f"SFI {sfi} — orta seviye; 20 m gündüz, 40 m gece için makul koşullar.")
        else:
            notes.append(f"SFI {sfi} — düşük aktivite; daha çok 40/80 m ve gece bantları öne çıkar.")
    except (TypeError, ValueError):
        pass
    try:
        k = float(k_raw)
        if k >= 5:
            notes.append(f"K-index {k:g} — jeomanyetik fırtına; yüksek enlemlerde HF bozulması, aurora VHF ihtimali.")
        elif k >= 4:
            notes.append(f"K-index {k:g} — aktif koşullar; polar yollar ve yüksek bantlarda dalgalanma olabilir.")
        else:
            notes.append(f"K-index {k:g} — jeomanyetik alan sakin; bantlar dengeli seyreder.")
    except (TypeError, ValueError):
        pass
    return notes


def tr_band_status(status: str) -> str:
    return BAND_TR.get(status, status or "—")


# --------------------------------------------------------------------------- #
# Rapor üretici
# --------------------------------------------------------------------------- #
def build_report(now_utc: dt.datetime, wwv: dict | None, ham: dict | None) -> str:
    date_str = now_utc.strftime("%Y-%m-%d")
    lines: list[str] = []
    lines.append(f"# 📻 Günlük 73 — {date_str}")
    lines.append("")
    lines.append(
        "> Otomatik günlük: NOAA SWPC (WWV) ve hamqsl.com (N0NBH) verilerinden "
        f"`scripts/generate.py` ile üretildi · {now_utc.strftime('%Y-%m-%d %H:%M')} UTC"
    )
    lines.append("")

    sfi = (ham or {}).get("sfi") or (wwv or {}).get("sfi") or ""
    a_idx = (ham or {}).get("a") or (wwv or {}).get("a") or ""
    k_idx = (wwv or {}).get("k") or (ham or {}).get("k") or ""

    lines.append("## ☀️ Uzay Havası")
    lines.append("")
    lines.append("| Ölçüm | Değer |")
    lines.append("|---|---|")
    if sfi:
        lines.append(f"| Solar Flux (SFI) | **{sfi}** |")
    if a_idx:
        lines.append(f"| Planetary A-index | {a_idx} |")
    if k_idx:
        lines.append(f"| Planetary K-index | {k_idx} |")
    if ham:
        if ham.get("xray"):
            lines.append(f"| X-ray (flare) | {ham['xray']} |")
        if ham.get("sunspots"):
            lines.append(f"| Sunspot sayısı | {ham['sunspots']} |")
        if ham.get("solarwind"):
            lines.append(f"| Güneş rüzgârı | {ham['solarwind']} km/s |")
        if ham.get("bz"):
            lines.append(f"| IMF Bz | {ham['bz']} nT |")
        if ham.get("geomag"):
            lines.append(f"| Jeomanyetik alan | {ham['geomag']} |")
        if ham.get("noise"):
            lines.append(f"| Sinyal gürültüsü | {ham['noise']} |")
    if not any([sfi, a_idx, k_idx, ham and ham.get("xray")]):
        lines.append("| Veri | Kaynaklara ulaşılamadı |")
    lines.append("")

    if ham and ham.get("bands"):
        lines.append("## 📶 HF Bant Durumları")
        lines.append("")
        lines.append("_hamqsl.com / N0NBH tahmini_")
        lines.append("")
        lines.append("| Bant | Gündüz | Gece |")
        lines.append("|---|---|---|")
        day = {name: status for name, t, status in ham["bands"] if t == "day"}
        night = {name: status for name, t, status in ham["bands"] if t == "night"}
        for name in list(dict.fromkeys([n for n, _, _ in ham["bands"]])):
            lines.append(
                f"| {name} | {tr_band_status(day.get(name, '—'))} | {tr_band_status(night.get(name, '—'))} |"
            )
        lines.append("")

    if ham and ham.get("vhf"):
        lines.append("## 📡 VHF Koşulları")
        lines.append("")
        for name, loc, status in ham["vhf"]:
            label = VHF_TR.get(name, name)
            where = f" ({loc.replace('_', ' ')})" if loc else ""
            lines.append(f"- **{label}**{where}: {tr_band_status(status)}")
        lines.append("")

    if wwv and wwv.get("commentary"):
        lines.append("## 📝 NOAA / WWV Özeti")
        lines.append("")
        for line in wwv["commentary"]:
            lines.append(f"- {line}")
        if wwv.get("issued"):
            lines.append("")
            lines.append(f"<sub>WWV rapor zamanı: {wwv['issued']}</sub>")
        lines.append("")

    notes = interpret(sfi, k_idx)
    if notes:
        lines.append("## 🎯 Kısa Yorum")
        lines.append("")
        for n in notes:
            lines.append(f"- {n}")
        lines.append("")

    if ham and ham.get("updated"):
        lines.append(f"<sub>hamqsl.com güncellemesi: {clean(ham['updated'])}</sub>")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append(
        "**73!** — Cengiz KAYA · TA1WSW · "
        "[QRZ](https://www.qrz.com/db/TA1WSW) · [amator.tr](https://amator.tr) · "
        "[cengizkaya.net](https://www.cengizkaya.net)"
    )
    lines.append("")
    return "\n".join(lines)


def build_readme(today_body: str, today: str) -> str:
    logs = sorted(LOGS.glob("*.md"), reverse=True)[:ARCHIVE_DAYS]
    archive = "\n".join(f"- [{p.stem}](logs/{p.name})" for p in logs)
    return f"""# 📻 Daily 73 — Günlük Amatör Telsiz & Uzay Havası Günlüğü

Her sabah **06:23 UTC (09:23 TSİ)**'de GitHub Actions ile çalışan küçük bir günlük:
[NOAA SWPC](https://services.swpc.noaa.gov/text/wwv.txt) WWV raporu ve
[hamqsl.com (N0NBH)](https://www.hamqsl.com/solarxml.php) verilerinden o günün
uzay havası (SFI, A/K index, X-ray, güneş rüzgârı), HF bant durumları ve VHF
koşullarını derler; `logs/` altına tarihli bir Markdown dosyası olarak ekler.

> **Neden var?** Günlük, gerçek veriyle beslenen ve okunabilir bir amatör telsiz
> kaydı oluşturur — boş commit değildir. Kaynak kod `scripts/generate.py`
> içindedir; veriler her çalıştırmada canlı çekilir.

---

## 🗓️ Son Rapor — {today}

{today_body}

---

## 🗂️ Arşiv (son {ARCHIVE_DAYS} gün)

{archive}

---

<sub>Otomatik üretim: `python scripts/generate.py` · Kaynaklar: NOAA SWPC (kamu malı) ve hamqsl.com (N0NBH) · 73! TA1WSW</sub>
"""


def main() -> int:
    now_utc = dt.datetime.now(dt.timezone.utc)
    today = now_utc.strftime("%Y-%m-%d")
    LOGS.mkdir(exist_ok=True)

    wwv: dict | None = None
    ham: dict | None = None

    try:
        wwv = parse_wwv(fetch(WWV_URL))
    except Exception as exc:  # noqa: BLE001
        print(f"[warn] WWV alinamadi: {exc}", file=sys.stderr)

    try:
        ham = parse_hamqsl(fetch(HAMQSL_URL))
    except Exception as exc:  # noqa: BLE001
        print(f"[warn] hamqsl alinamadi: {exc}", file=sys.stderr)

    if not wwv and not ham:
        print("[error] Iki kaynaga da ulasilamadi; rapor yazilmadi.", file=sys.stderr)
        return 1

    body = build_report(now_utc, wwv, ham)
    (LOGS / f"{today}.md").write_text(body, encoding="utf-8")

    # README'yi yaz (bugünün raporu gömülü + arşiv)
    README.write_text(build_readme(body, today), encoding="utf-8")
    print(f"[ok] logs/{today}.md ve README.md yazildi")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
