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

## 🗓️ Son Rapor — 2026-12-23

# 📻 Günlük 73 — 2026-12-23

> Otomatik günlük: NOAA SWPC (WWV) ve hamqsl.com (N0NBH) verilerinden `scripts/generate.py` ile üretildi · 2026-12-23 19:00 UTC

## ☀️ Uzay Havası

| Ölçüm | Değer |
|---|---|
| Solar Flux (SFI) | **87** |
| Planetary A-index | 3 |
| Planetary K-index | 4.67 |
| X-ray (flare) | B2.6 |
| Sunspot sayısı | 16 |
| Güneş rüzgârı | 437.6 km/s |
| IMF Bz | 10.7 nT |
| Jeomanyetik alan | ACTIVE |
| Sinyal gürültüsü | S3-S4 |

## 📶 HF Bant Durumları

_hamqsl.com / N0NBH tahmini_

| Bant | Gündüz | Gece |
|---|---|---|
| 80m-40m | Zayıf | Orta |
| 30m-20m | Orta | Orta |
| 17m-15m | Zayıf | Zayıf |
| 12m-10m | Zayıf | Zayıf |

## 📡 VHF Koşulları

- **VHF Aurora** (northern hemi): Bant kapalı
- **E-Skip (Sporadik E)** (europe): Bant kapalı
- **E-Skip (Sporadik E)** (north america): Bant kapalı
- **E-Skip (Sporadik E)** (europe 6m): Bant kapalı
- **E-Skip (Sporadik E)** (europe 4m): Bant kapalı

## 📝 NOAA / WWV Özeti

- Geomagnetic storms reaching the G1 level occurred.
- Space weather for the next 24 hours is predicted to be minor.
- Geomagnetic storms reaching the G1 level are expected.

<sub>WWV rapor zamanı: 2026 Dec 23 1810 UTC</sub>

## 🎯 Kısa Yorum

- SFI 87 — düşük aktivite; daha çok 40/80 m ve gece bantları öne çıkar.
- K-index 4.67 — aktif koşullar; polar yollar ve yüksek bantlarda dalgalanma olabilir.

<sub>hamqsl.com güncellemesi: 23 Dec 2026 1900 GMT</sub>

---

**73!** — Cengiz KAYA · TA1WSW · [QRZ](https://www.qrz.com/db/TA1WSW) · [amator.tr](https://amator.tr) · [cengizkaya.net](https://www.cengizkaya.net)


---

## 🗂️ Arşiv (son 21 gün)

- [2026-12-23](logs/2026-12-23.md)
- [2026-12-22](logs/2026-12-22.md)
- [2026-12-21](logs/2026-12-21.md)

---

<sub>Otomatik üretim: `python scripts/generate.py` · Kaynaklar: NOAA SWPC (kamu malı) ve hamqsl.com (N0NBH) · 73! TA1WSW</sub>
