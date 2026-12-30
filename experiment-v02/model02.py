#!/usr/bin/env python3
"""CRASNOVA experiment: illustrative fiscal and demand-feedback scenarios.
No external packages; standard Python. Not a forecast, does not alter Manager.
"""
import csv, json, math, sys
from pathlib import Path
from dataclasses import dataclass, asdict, replace

@dataclass(frozen=True)
class Params:
    years:int=10
    population:int=1000
    workers:int=500
    hours:float=160
    net_wage:float=30000
    payroll_receipts:float=18000
    benefit:float=12000
    other_spending:float=90000000
    wage_spend:float=.85
    benefit_spend:float=.95
    ubi_spend:float=.9
    domestic_share:float=.8
    marginal_indirect_tax:float=.12
    automation_rate:float=.03
    offset_new_jobs:float=.30
    demand_jobs_elasticity:float=.30
    tech_cost_share:float=.35
    incremental_margin:float=.25
    profit_tax:float=.20
    dividend_share:float=.40
    ubi_target:float=5000
    base_revenue:float=323109620.0
    base_expenditure:float=340057532.5

NAMES={"A":"Bez změny systému", "B":"Sdílení práce", "C":"Dividenda + základní příjem"}
def run(p, mode, pensioners=0.0, pension_cap=5000.0):
    assert 0<=p.automation_rate<1 and 0<=p.offset_new_jobs<=1
    assert 0<=p.dividend_share<=1 and 0<=p.profit_tax<=1
    assert 0<=p.tech_cost_share<=1 and 0<p.workers<=p.population
    base_wage=p.workers*p.net_wage*12
    spend_base=base_wage*p.wage_spend+p.other_spending
    turnover0=spend_base*p.domestic_share
    previous_turnover=turnover0
    cumulative_change=0
    rows=[]
    for year in range(p.years+1):
        gross_displaced=p.workers*(1-(1-p.automation_rate)**year)
        new_fte=gross_displaced*p.offset_new_jobs
        structural=p.workers-gross_displaced+new_fte
        # Demand affects next year's capacity relative to unchanged demand, not new technological savings.
        demand_ratio=previous_turnover/turnover0
        demand_effect=structural*p.demand_jobs_elasticity*(demand_ratio-1)
        fte=min(p.workers,max(0,structural+demand_effect))
        if mode=="B":
            employed=p.workers if fte>0 else 0
            unemployed=p.workers-employed
            hours=p.hours*fte/p.workers
        else:
            employed=fte
            unemployed=p.workers-employed
            hours=p.hours if employed else 0
        wage=fte*p.net_wage*12
        unemployment_gross=unemployed*p.benefit*12
        unemployment_overlap=(unemployed*min(p.ubi_target,p.benefit)*12 if mode=="D" and year>0 else 0)
        benefits=unemployment_gross-unemployment_overlap
        pension_overlap=(pensioners*min(p.ubi_target,pension_cap)*12 if mode=="D" and year>0 else 0)
        ubi=p.population*p.ubi_target*12 if mode in ("C","D") and year>0 else 0
        income=wage+benefits+ubi-pension_overlap
        consumption=wage*p.wage_spend+unemployment_gross*p.benefit_spend+(ubi-pension_overlap-unemployment_overlap)*p.ubi_spend+p.other_spending
        turnover=consumption*p.domestic_share
        # Tax receipts are changes from baseline, avoiding re-adding already included receipts.
        payroll_delta=(fte-p.workers)*p.payroll_receipts*12
        indirect_delta=(turnover-turnover0)*p.marginal_indirect_tax
        # Technology savings credited only for the net structural FTE decline, not demand-driven layoffs.
        gross_savings=(p.workers-structural)*(p.net_wage+p.payroll_receipts)*12
        tech_cost=gross_savings*p.tech_cost_share
        # Incremental margin applied to turnover EXCLUDING indirect tax. No loss tax credit modeled.
        margin_effect=(turnover-turnover0)*(1-p.marginal_indirect_tax)*p.incremental_margin
        incremental_profit=gross_savings-tech_cost+margin_effect
        profit_tax=max(0,incremental_profit)*p.profit_tax
        distributable=max(0,incremental_profit-profit_tax)
        # Positive demand-induced margin is not attributed to technology.
        technology_profit=max(0,gross_savings-tech_cost+min(0,margin_effect))
        eligible_after_tax=min(distributable,technology_profit*(1-p.profit_tax))
        dividend=eligible_after_tax*p.dividend_share if mode in ("C","D") and year>0 else 0
        revenue=p.base_revenue+payroll_delta+indirect_delta+profit_tax+dividend
        expenditure=p.base_expenditure+benefits+ubi-pension_overlap
        balance=revenue-expenditure
        fiscal_change=balance-(p.base_revenue-p.base_expenditure)
        cumulative_change+=fiscal_change
        row=dict(scenario=mode,year=year,tech_displaced_fte=gross_displaced,new_jobs_fte=new_fte,
                 structural_fte=structural,demand_effect_fte=demand_effect,fte=fte,
                 employed=employed,unemployed=unemployed,hours_month=hours,
                 net_wages=wage,unemployment_gross=unemployment_gross,unemployment_overlap=unemployment_overlap,pension_overlap=pension_overlap,extra_benefits=benefits,ubi_cost=ubi,household_income=income,
                 spending=consumption,domestic_turnover=turnover,turnover_change_pct=(turnover/turnover0-1)*100,
                 payroll_delta=payroll_delta,indirect_delta=indirect_delta,
                 gross_tech_savings=gross_savings,tech_cost=tech_cost,
                 margin_effect=margin_effect,incremental_profit=incremental_profit,
                 incremental_profit_tax=profit_tax,eligible_technology_profit_after_tax=eligible_after_tax,technology_dividend=dividend,
                 ubi_uncovered=max(0,ubi-dividend-pension_overlap-unemployment_overlap),public_revenue=revenue,public_expenditure=expenditure,
                 balance=balance,change_vs_baseline=fiscal_change,cumulative_change=cumulative_change)
        assert abs(balance-(p.base_revenue-p.base_expenditure+payroll_delta+indirect_delta+profit_tax+dividend-benefits-ubi+pension_overlap))<1e-5
        assert abs(employed+unemployed-p.workers)<1e-6
        assert abs(fte-employed*hours/p.hours)<1e-6
        assert dividend<=distributable+1e-6
        rows.append(row)
        previous_turnover=turnover
    return rows

def write_csv(path, rows):
    with path.open("w",encoding="utf-8-sig",newline="") as file:
        w=csv.DictWriter(file,fieldnames=list(rows[0]),delimiter=";")
        w.writeheader()
        for row in rows:
            w.writerow({k:(f"{v:.2f}".replace(".",",") if isinstance(v,float) else v) for k,v in row.items()})
