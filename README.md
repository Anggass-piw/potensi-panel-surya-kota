# potensi-panel-surya-kota

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Energi%20%26%20Air-F59E0B?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Analisis potensi PLTS atap per kota: estimasi produksi tahunan (specific yield), kelayakan finansial (payback, NPV, LCOE), peringkat kota, grafik, dan API Flask.

![Preview potensi-panel-surya-kota](assets/preview.png)

## Struktur Proyek

```
potensi-panel-surya-kota/
├── .gitignore
├── app.py
├── requirements.txt
├── data/
│   ├── irradiance_cities.csv
├── src/
│   ├── city_ranking.py
│   ├── payback_npv.py
│   ├── pv_yield.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/city_ranking.py
python src/payback_npv.py
python app.py  # demo CLI; endpoint Flask: /est, /ranking
```

Grafik peringkat tersimpan di `ranking_surya.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
