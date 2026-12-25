"""Aplikasi kalkulator potensi PLTS atap per kota (Flask + demo CLI)."""
import sys
from pathlib import Path
from flask import Flask, jsonify, request

sys.path.insert(0, str(Path(__file__).parent / "src"))
from city_ranking import rank_cities
from pv_yield import load_cities, annual_yield_kwh
from payback_npv import finance

app = Flask(__name__)


def estimate(city=None, capacity_kwp=3.0, surplus_export_pct=0.3):
    cities = load_cities()
    if city:
        sub = cities[cities["city"].str.lower() == city.lower()]
        if sub.empty:
            return {"error": f"kota {city} tidak ditemukan"}
        c = sub.iloc[0]
    else:
        c = cities.sort_values("ghi_kwh_m2_day", ascending=False).iloc[0]
    y = annual_yield_kwh(capacity_kwp, c["ghi_kwh_m2_day"])
    f = finance(capacity_kwp, y["specific_yield_kwh_per_kwp"], c["electricity_tariff_rp_kwh"], surplus_export_pct=surplus_export_pct)
    return {"city": c["city"], "capacity_kwp": capacity_kwp, "specific_yield_kwh_per_kwp": y["specific_yield_kwh_per_kwp"], **f}


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/est")
def est():
    return jsonify(estimate(request.args.get("kota"), float(request.args.get("kapasitas_kwp", 3.0)),
                            float(request.args.get("ekspor", 0.3))))


@app.get("/ranking")
def ranking():
    return jsonify({"ranking": rank_cities().head(10).to_dict("records")})


if __name__ == "__main__":
    df = rank_cities()
    print("Kota terbaik untuk PLTS atap 3 kWp:")
    print(df.head(5)[["city", "specific_yield_kwh_per_kwp", "lcoe_rp_kwh", "payback_years", "npv_rp"]].to_string(index=False))
    print("estimasi Jakarta:", estimate("Jakarta"))
