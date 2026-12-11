"""Reproduce Project Northstar valuation and acquisition sensitivities.
All values in CAD millions except per-share metrics, ratios and percentages.
No network, proprietary data or third-party package required.
Run: python analysis.py
"""
from pathlib import Path
import csv
import json

BASE = Path(__file__).resolve().parent
DATA = json.loads((BASE / "inputs.json").read_text())
H, A, T = (DATA[k] for k in ("history", "assumptions", "target"))

def forecast(a):
    rev = H["revenue"]
    nwc = H["receivables"] + H["inventory"] - H["payables"]
    rows = []
    for year in range(2026, 2031):
        rev *= 1 + a["growth"]
        ebitda = rev * a["margin"]
        da = rev * (a["dep"] + a["amort"])
        ebit = ebitda - da
        ni = (ebit - H["funded_debt"] * a["funded_interest"]) * (1 - a["tax"])
        next_nwc = rev * a["nwc"]
        fcf = ebit * (1 - a["tax"]) + da + nwc - next_nwc - rev * a["capex"]
        rows.append(dict(year=year, revenue=rev, ebitda=ebitda, ebit=ebit, net_income=ni, ufcf=fcf))
        nwc = next_nwc
    return rows

def dcf(rows, a, wacc=None, terminal_growth=None):
    if wacc is None:
        wacc = (a["risk_free"] + a["beta"] * a["erp"]) * (1-a["debt_weight"]) + a["funded_interest"]*(1-a["tax"])*a["debt_weight"]
    g = a["terminal_growth"] if terminal_growth is None else terminal_growth
    if wacc <= g:
        raise ValueError("WACC must exceed terminal growth")
    pv_fcf = sum(r["ufcf"]/(1+wacc)**i for i,r in enumerate(rows,1))
    pv_tv = rows[-1]["ufcf"]*(1+g)/(wacc-g)/(1+wacc)**len(rows)
    ev = pv_fcf + pv_tv
    equity = ev - H["funded_debt"] + H["cash"]
    return dict(wacc=wacc, enterprise_value=ev, equity_value=equity, per_share=equity/H["shares"], terminal_share=pv_tv/ev)

def deal(t, a, ni):
    ev = t["ebitda"] * t["multiple"]
    uses = ev + t["fees"]
    debt, equity = uses*t["debt_fraction"], uses*(1-t["debt_fraction"])
    new_shares = equity/H["share_price"]
    incr_ni = (t["ebitda"]-t["da"]+t["synergies"]*t["realization"]-debt*t["interest"]-t["ppa_amort"]-t["fees"])*(1-a["tax"])
    eps = ni/H["shares"]
    pf_eps = (ni+incr_ni)/(H["shares"]+new_shares)
    base_cash_ebitda = H["adj_ebitda"]-H["lease_principal"]-H["lease_interest"]
    leverage = (H["funded_debt"]-H["cash"]+debt)/(base_cash_ebitda+t["ebitda"]+t["synergies"]*t["realization"])
    return dict(ev=ev, uses=uses, new_debt=debt, new_equity=equity, new_shares=new_shares, standalone_eps=eps, pro_forma_eps=pf_eps, accretion=pf_eps/eps-1, leverage=leverage, headroom=a["guardrail"]-leverage)

def write_csv(name, rows):
    with (BASE/name).open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

if __name__ == "__main__":
    rows = forecast(A)
    v = dcf(rows, A)
    tx = deal(T, A, rows[0]["net_income"])
    assert v["enterprise_value"] > 0, "Review valuation assumptions"
    assert abs(tx["new_debt"]+tx["new_equity"]-tx["uses"]) < 1e-9
    write_csv("forecast_output.csv", rows)
    sens = [dict(wacc=v["wacc"]+i*.01, terminal_growth=A["terminal_growth"]+j*.005, per_share=dcf(rows,A,v["wacc"]+i*.01,A["terminal_growth"]+j*.005)["per_share"]) for i in range(-2,3) for j in range(-2,3)]
    write_csv("valuation_sensitivity.csv", sens)
    scenarios = []
    for mult in range(4,9):
        for syn in range(1,6):
            out = deal(dict(T,multiple=mult,synergies=syn),A,rows[0]["net_income"])
            scenarios.append(dict(multiple=mult,run_rate_synergies=syn,**out,passes_screen=out["accretion"]>0 and out["leverage"]<=A["guardrail"]))
    write_csv("deal_sensitivity.csv", scenarios)
    candidates = [("Northstar",10,6,3,100,5),("Maple",8,7,1,95,4),("Boreal",12,5.5,2,110,4),("Cedar",5,8,0.5,70,3)]
    screened=[]
    for name, ebitda, mult, syn, revenue, fit in candidates:
        t=dict(T,ebitda=ebitda,multiple=mult,synergies=syn,revenue=revenue,da=.2*ebitda)
        out=deal(t,A,rows[0]["net_income"])
        passed=out["accretion"]>0 and out["leverage"]<=A["guardrail"] and fit>=4
        screened.append(dict(target=name,strategic_fit_assumed=fit,revenue=revenue,margin=ebitda/revenue,**out,passes_screen=passed))
    screened.sort(key=lambda r:(not r["passes_screen"],-r["accretion"]))
    write_csv("target_screen.csv",screened)
    (BASE/"results.json").write_text(json.dumps({"valuation":v,"deal":tx},indent=2)+"\n")
    print(json.dumps({"valuation":v,"deal":tx},indent=2))
