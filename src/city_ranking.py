"""Peringkat kota berdasarkan kelayakan PLTS atap (NPV, payback, LCOE)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from pv_yield import load_cities, annual_yield_kwh
from payback_npv import finance

ROOT = Path(__file__).resolve().parents[1]


def rank_cities(capacity_kwp=3.0, surplus_export_pct=0.3):
    cities = load_cities()
    rows = []
    for _, c in cities.iterrows():
        y = annual_yield_kwh(capacity_kwp, c["ghi_kwh_m2_day"])
        f = finance(capacity_kwp, y["specific_yield_kwh_per_kwp"], c["electricity_tariff_rp_kwh"],
                    surplus_export_pct=surplus_export_pct)
        rows.append({"city": c["city"], "province": c["province"], "ghi_kwh_m2_day": c["ghi_kwh_m2_day"],
                     "specific_yield_kwh_per_kwp": y["specific_yield_kwh_per_kwp"],
                     "lcoe_rp_kwh": f["lcoe_rp_kwh"], "payback_years": f["payback_years"],
                     "npv_rp": f["npv_rp"], "roi_25yr_pct": f["roi_25yr_pct"],
                     "annual_savings_rp": f["annual_savings_year1_rp"]})
    df = pd.DataFrame(rows).sort_values("npv_rp", ascending=False).reset_index(drop=True)
    df.insert(0, "peringkat", df.index + 1)
    return df


def plot_ranking(df=None, out=ROOT / "ranking_surya.png"):
    df = rank_cities() if df is None else df
    fig, axes = plt.subplots(1, 2, figsize=(13, 6))
    axes[0].barh(df["city"][::-1], df["npv_rp"][::-1] / 1e6, color="#f9a825")
    axes[0].set_xlabel("NPV 25 tahun (juta Rp)"); axes[0].set_title("Peringkat NPV PLTS Atap 3 kWp"); axes[0].grid(alpha=0.3, axis="x")
    axes[1].scatter(df["ghi_kwh_m2_day"], df["lcoe_rp_kwh"], s=df["annual_savings_rp"] / 9000, c="#ef6c00", edgecolor="black", alpha=0.8)
    for _, r in df.iterrows():
        axes[1].annotate(r["city"], (r["ghi_kwh_m2_day"], r["lcoe_rp_kwh"]), fontsize=7, xytext=(4, 3), textcoords="offset points")
    axes[1].set_xlabel("GHI (kWh/m2/hari)"); axes[1].set_ylabel("LCOE (Rp/kWh)"); axes[1].set_title("Iradiasi vs LCOE"); axes[1].grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out


if __name__ == "__main__":
    df = rank_cities()
    print(df[["peringkat", "city", "specific_yield_kwh_per_kwp", "lcoe_rp_kwh", "payback_years", "npv_rp"]].to_string(index=False))
    print("grafik:", plot_ranking(df))
