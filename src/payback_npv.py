"""Analisis kelayakan finansial PLTS: payback period, NPV, dan LCOE."""
import numpy as np


def finance(capacity_kwp, specific_yield_kwh_per_kwp, tariff_rp_kwh, capex_per_kwp=10_500_000,
            opex_pct=0.01, degradation=0.005, years=25, discount_rate=0.08, surplus_export_pct=0.0, export_tariff_pct=0.65):
    capex = capacity_kwp * capex_per_kwp
    opex = capex * opex_pct
    cashflows, savings_list = [-capex], []
    for y in range(years):
        production = capacity_kwp * specific_yield_kwh_per_kwp * (1 - degradation) ** y
        exported = production * surplus_export_pct
        self_used = production - exported
        savings = self_used * tariff_rp_kwh + exported * tariff_rp_kwh * export_tariff_pct
        net = savings - opex
        savings_list.append(savings); cashflows.append(net)
    cumulative, payback = -capex, None
    for y, cf in enumerate(cashflows[1:], start=1):
        cumulative += cf
        if payback is None and cumulative >= 0:
            payback = y - 1 + (-(cumulative - cf) / cf)
    npv = -capex + sum(cf / (1 + discount_rate) ** (y + 1) for y, cf in enumerate(cashflows[1:]))
    total_prod = sum(capacity_kwp * specific_yield_kwh_per_kwp * (1 - degradation) ** y for y in range(years))
    lcoe = (capex + sum(opex / (1 + discount_rate) ** (y + 1) for y in range(years))) / \
           sum(capacity_kwp * specific_yield_kwh_per_kwp * (1 - degradation) ** y / (1 + discount_rate) ** (y + 1) for y in range(years))
    roi_pct = (sum(cf for cf in cashflows[1:]) - capex) / capex * 100
    return {"capex_rp": round(capex, 0), "annual_savings_year1_rp": round(savings_list[0], 0),
            "payback_years": round(payback, 2) if payback is not None else None,
            "npv_rp": round(npv, 0), "lcoe_rp_kwh": round(lcoe, 1), "roi_25yr_pct": round(roi_pct, 1),
            "total_production_kwh": round(total_prod, 0)}


if __name__ == "__main__":
    print(finance(3.0, 1400, 1500, surplus_export_pct=0.3))
