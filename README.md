# potensi-panel-surya-kota

Analisis potensi PLTS atap per kota: estimasi produksi tahunan (specific yield), kelayakan finansial (payback, NPV, LCOE), peringkat kota, grafik, dan API Flask.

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
