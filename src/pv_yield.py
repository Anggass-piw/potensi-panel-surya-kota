"""Estimasi produksi listrik PLTS atap dari iradiasi harian kota."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PERFORMANCE_RATIO = 0.80


def load_cities(path=ROOT / "data/irradiance_cities.csv"):
    return pd.read_csv(path)


def annual_yield_kwh(capacity_kwp, ghi_kwh_m2_day, performance_ratio=PERFORMANCE_RATIO, degradation=0.005, years=25):
    """Spesific yield (kWh/kWp/tahun) dan produksi tahun ke-n dengan degradasi."""
    year1 = ghi_kwh_m2_day * 365 * performance_ratio
    years_kwh = [capacity_kwp * year1 * (1 - degradation) ** y for y in range(years)]
    return {"specific_yield_kwh_per_kwp": round(year1, 1), "year1_kwh": round(years_kwh[0], 1),
            "yearly_kwh": [round(v, 0) for v in years_kwh], "lifetime_kwh": round(sum(years_kwh), 0)}


def daily_profile(ghi_kwh_m2_day):
    """Profil produksi relatif per jam (0-23) berbentuk kurva matahari."""
    import numpy as np
    hours = np.arange(24)
    curve = np.clip(np.sin(np.pi * (hours - 6) / 12), 0, None)
    curve = curve / curve.sum() if curve.sum() > 0 else curve
    return (curve * ghi_kwh_m2_day).round(3).tolist()


if __name__ == "__main__":
    c = load_cities()
    print("contoh yield Surabaya:", annual_yield_kwh(3.0, float(c.loc[c.city == "Surabaya", "ghi_kwh_m2_day"].iloc[0]))["specific_yield_kwh_per_kwp"], "kWh/kWp/tahun")
