# 📻 Daily 73 — Günlük Amatör Telsiz & Uzay Havası Günlüğü

Her sabah **06:23 UTC (09:23 TSİ)**'de GitHub Actions ile çalışan küçük bir günlük:
[NOAA SWPC](https://services.swpc.noaa.gov/text/wwv.txt) WWV raporu ve
[hamqsl.com (N0NBH)](https://www.hamqsl.com/solarxml.php) verilerinden o günün
uzay havası (SFI, A/K index, X-ray, güneş rüzgârı), HF bant durumları ve VHF
koşullarını derler; `logs/` altına tarihli bir Markdown dosyası olarak ekler.

> **Neden var?** Günlük, gerçek veriyle beslenen ve okunabilir bir amatör telsiz
> kaydı oluşturur — boş commit değildir. Kaynak kod `scripts/generate.py`
> içindedir; veriler her çalıştırmada canlı çekilir.

---

## 🗓️ Son Rapor — 2026-12-29

# 📻 Günlük 73 — 2026-12-29

> Otomatik günlük: NOAA SWPC (WWV) ve hamqsl.com (N0NBH) verilerinden `scripts/generate.py` ile üretildi · 2026-12-29 15:15 UTC

## ☀️ Uzay Havası

| Ölçüm | Değer |
|---|---|
| Solar Flux (SFI) | **105** |
| Planetary A-index | 6 |
| Planetary K-index | 2.33 |
| X-ray (flare) | B3.6 |
| Sunspot sayısı | 61 |
| Güneş rüzgârı | 613.0 km/s |
| IMF Bz | -2.3 nT |
| Jeomanyetik alan | VR QUIET |
| Sinyal gürültüsü | S0-S1 |

## 📶 HF Bant Durumları

_hamqsl.com / N0NBH tahmini_

| Bant | Gündüz | Gece |
|---|---|---|
| 80m-40m | Orta | İyi |
| 30m-20m | İyi | İyi |
| 17m-15m | Orta | Orta |
| 12m-10m | Zayıf | Zayıf |

## 📡 VHF Koşulları

- **VHF Aurora** (northern hemi): Bant kapalı
- **E-Skip (Sporadik E)** (europe): Bant kapalı
- **E-Skip (Sporadik E)** (north america): Bant kapalı
- **E-Skip (Sporadik E)** (europe 6m): Bant kapalı
- **E-Skip (Sporadik E)** (europe 4m): Bant kapalı

## 📝 NOAA / WWV Özeti

- No space weather storms were observed for the past 24 hours.
- No space weather storms are predicted for the next 24 hours.

<sub>WWV rapor zamanı: 2026 Dec 29 1510 UTC</sub>

## 🎯 Kısa Yorum

- SFI 105 — orta seviye; 20 m gündüz, 40 m gece için makul koşullar.
- K-index 2.33 — jeomanyetik alan sakin; bantlar dengeli seyreder.

<sub>hamqsl.com güncellemesi: 29 Dec 2026 1515 GMT</sub>

---

**73!** — Cengiz KAYA · TA1WSW · [QRZ](https://www.qrz.com/db/TA1WSW) · [amator.tr](https://amator.tr) · [cengizkaya.net](https://www.cengizkaya.net)


---

## 🗂️ Arşiv (son 21 gün)

- [2026-12-29](logs/2026-12-29.md)
- [2026-12-28](logs/2026-12-28.md)
- [2026-12-27](logs/2026-12-27.md)
- [2026-12-26](logs/2026-12-26.md)
- [2026-12-25](logs/2026-12-25.md)
- [2026-12-24](logs/2026-12-24.md)
- [2026-12-23](logs/2026-12-23.md)
- [2026-12-22](logs/2026-12-22.md)
- [2026-12-21](logs/2026-12-21.md)

---

<sub>Otomatik üretim: `python scripts/generate.py` · Kaynaklar: NOAA SWPC (kamu malı) ve hamqsl.com (N0NBH) · 73! TA1WSW</sub>
