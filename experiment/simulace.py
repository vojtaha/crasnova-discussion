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
def run(p, mode):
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
        benefits=unemployed*p.benefit*12
        ubi=p.population*p.ubi_target*12 if mode=="C" and year>0 else 0
        income=wage+benefits+ubi
        consumption=wage*p.wage_spend+benefits*p.benefit_spend+ubi*p.ubi_spend+p.other_spending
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
        dividend=eligible_after_tax*p.dividend_share if mode=="C" and year>0 else 0
        revenue=p.base_revenue+payroll_delta+indirect_delta+profit_tax+dividend
        expenditure=p.base_expenditure+benefits+ubi
        balance=revenue-expenditure
        fiscal_change=balance-(p.base_revenue-p.base_expenditure)
        cumulative_change+=fiscal_change
        row=dict(scenario=mode,year=year,tech_displaced_fte=gross_displaced,new_jobs_fte=new_fte,
                 structural_fte=structural,demand_effect_fte=demand_effect,fte=fte,
                 employed=employed,unemployed=unemployed,hours_month=hours,
                 net_wages=wage,extra_benefits=benefits,ubi_cost=ubi,household_income=income,
                 spending=consumption,domestic_turnover=turnover,turnover_change_pct=(turnover/turnover0-1)*100,
                 payroll_delta=payroll_delta,indirect_delta=indirect_delta,
                 gross_tech_savings=gross_savings,tech_cost=tech_cost,
                 margin_effect=margin_effect,incremental_profit=incremental_profit,
                 incremental_profit_tax=profit_tax,eligible_technology_profit_after_tax=eligible_after_tax,technology_dividend=dividend,
                 ubi_uncovered=max(0,ubi-dividend),public_revenue=revenue,public_expenditure=expenditure,
                 balance=balance,change_vs_baseline=fiscal_change,cumulative_change=cumulative_change)
        assert abs(balance-(p.base_revenue-p.base_expenditure+payroll_delta+indirect_delta+profit_tax+dividend-benefits-ubi))<1e-5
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

def checks(p):
    for mode in NAMES:
        no=run(replace(p,automation_rate=0,ubi_target=0),mode)
        assert all(abs(r["change_vs_baseline"])<1e-6 for r in no)
        assert all(abs(r["turnover_change_pct"])<1e-6 for r in no)
        assert all(abs(r["fte"]-p.workers)<1e-6 for r in no)
    a=run(p,"A"); b=run(p,"B"); c=run(p,"C")
    assert a[0]["balance"]==b[0]["balance"]==c[0]["balance"]
    assert c[1]["ubi_cost"]==p.population*p.ubi_target*12
    assert run(replace(p,offset_new_jobs=1,ubi_target=0),"A")[-1]["unemployed"]<1e-6
    assert all(r["unemployed"]==0 for r in b)
    assert all(r["technology_dividend"]==0 for r in run(replace(p,automation_rate=0),"C"))
    return a,b,c

def main():
    root=Path(__file__).resolve().parent
    p=Params(**json.loads((root/"parametry.json").read_text()))
    a,b,c=checks(p)
    rows=a+b+c
    write_csv(root/"vysledky.csv",rows)
    sensitivity=[]
    variations={"Základní":p, "Pomalejší automatizace (1 %)":replace(p,automation_rate=.01),
                "Rychlejší automatizace (5 %)":replace(p,automation_rate=.05),
                "Žádné nové pozice":replace(p,offset_new_jobs=0),
                "75 % pozic nahrazeno novými":replace(p,offset_new_jobs=.75),
                "Plné vyrovnání novými pozicemi":replace(p,offset_new_jobs=1),
                "Bez zpětné vazby do zaměstnanosti":replace(p,demand_jobs_elasticity=0),
                "Vyšší odvod z nového zisku (80 %)":replace(p,dividend_share=.8),
                "Nižší cíl příjmu (2500 Kč)":replace(p,ubi_target=2500)}
    for label,q in variations.items():
        for mode in NAMES:
            final=run(q,mode)[-1]
            sensitivity.append(dict(varianta=label,**final))
    write_csv(root/"citlivost_rok10.csv",sensitivity)
    (root/"vysledky.json").write_text(json.dumps({"parameters":asdict(p),"results":rows,"sensitivity":sensitivity},ensure_ascii=False,indent=2)+"\n")
    def m(v):return f"{v/1e6:.2f}".replace(".",",")
    def n(v):return f"{v:.1f}".replace(".",",")
    markdown=["# CRASNOVA – dynamický experiment 0.1 (30. 12. 2026)", "",
        "Jde o hypotetický zátěžový test, nikoli odhad skutečného českého trhu práce. Popis níže dokumentuje původní konfiguraci; aktuální parametry konkrétního běhu jsou vždy uloženy ve vysledky.json. Rok 0 = společný výchozí stav. Veškeré částky jsou v konstantních Kč výchozího roku.",
        "", "## Výchozí předpoklady", "",
        f"- {p.population} obyvatel, {p.workers} počátečních ekvivalentů plného úvazku (FTE), mzda čistá {p.net_wage:,.0f} Kč/měsíc a modelové příjmy veřejných rozpočtů z práce {p.payroll_receipts:,.0f} Kč/FTE/měsíc.",
        "- Každý rok automatizace nahradí 3 % z dosud nenahrazené původní práce; nové pozice vykompenzují 30 % takto ztracené práce. Vznik nových pozic není dvojitě přičtený.",
        "- Dávka 12 000 Kč na dodatečně nezaměstnaného měsíčně (hypotéza, nikoli zákonná sazba). Jiné existující příjmy a výdaje zůstávají konstantní.",
        "- Spotřeba 85 % čistých mezd, 95 % dávek, 90 % nového základního příjmu. Ostatní spotřeba 90 mil. Kč/rok. Domácí obrat = 80 % spotřeby. Změna domácího obratu působí s ročním zpožděním na potřebnou práci (elasticita 0,30).",
        "- Marginální efektivní nepřímá daň z domácího obratu 12 %. Technologické provozní a anualizované kapitálové náklady 35 % strukturální úspory práce. Modelová příspěvková marže 25 % z obratu po nepřímé dani a daň z kladného dodatečného zisku 20 %. V C je 40 % čistého dodatečného technologického zisku odvedeno veřejnému fondu. Záporný poptávkový efekt snižuje výnos; kladné zisky ze zvýšené poptávky do dividendy nezapočítáváme, protože by se tím mohl nezajištěný transfer zdánlivě financovat sám.",
        "- Fiskální rámec: dříve uložená reference ČR 2025 na 1 000 obyvatel; výchozí příjmy 323,11 mil. Kč, výdaje 340,06 mil. Kč. K těmto základům přičítáme pouze změny. Statistická data zde znovu neověřujeme; všechny ostatní vstupy jsou hypotetické.",
        "", "## Scénáře", "",
        "A: pracovní místa klesají podle automatizace, vzniku nových pracovních míst a poptávky. Nově nezaměstnaní mají dávku.",
        "B: stejný FTE požadavek je rozdělen mezi původní pracovníky; mzda úměrně klesá s hodinami, žádná veřejná kompenzace mzdy. Nepředpokládáme automatické zachování kupní síly.",
        "C: stejné pravidlo pro FTE a nezaměstnanost jako A, plus 5 000 Kč/os./měsíc včetně dětí od roku 1 a dodatečný odvod ze zisku. Příjem je zatím modelován bez nahrazení stávajících dávek. Schodek vyjadřuje nezajištěné financování; nejedná se o samofinancovaný systém.",
        "", "## Výsledky (na 1 000 obyvatel, peněžní částky mil. Kč za rok)", "",
        "| Scénář | Rok | Zaměstnaní | Nezam. | h/měs. | Příjmy domácností* | Domácí obrat | Dodatečné dávky | Dividenda | Saldo veřejných financí |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for mode, series in zip(NAMES,(a,b,c)):
        for r in series:
            if r["year"] in (0,1,5,10):
                markdown.append(f'|{mode}|{r["year"]}|{n(r["employed"])}|{n(r["unemployed"])}|{n(r["hours_month"])}|{m(r["household_income"])}|{m(r["domestic_turnover"])}|{m(r["extra_benefits"])}|{m(r["technology_dividend"])}|{m(r["balance"])}|')
    markdown += ["","* Sledované čisté mzdy a nové dávky včetně UBI; konstantní ostatní příjmy nejsou součástí tohoto ukazatele. Pracující/nezaměstnaní jsou modelové očekávané počty, ne celé konkrétní osoby.",
        "", "## Interpretace","",
        f'- A, 10. rok: proti stejnému fiskálnímu základu dodatečné zhoršení {m(-a[-1]["change_vs_baseline"])} mil. Kč za rok; kumulativně {m(-a[-1]["cumulative_change"])} mil. Kč za roky 1–10 (bez úroků). Pokles obratu {n(-a[-1]["turnover_change_pct"])} %.',
        f'- B, 10. rok: {n(b[-1]["hours_month"])} h/měsíc na původního pracovníka; sdílení práce bez doplatku mzdy samo nezaručí poptávku.',
        f'- C, 10. rok: dodatečná technologická dividenda {m(c[-1]["technology_dividend"])} mil. Kč z cílových {m(c[-1]["ubi_cost"])} mil. Kč ročně. Zbytek je nekrytý dividendou; rozdíl není totéž co celkový fiskální schodek.',
        "Výsledky nejsou důkazem nadřazenosti modelu C. C obsahuje dodatečný transfer financovaný zčásti schodkem, proto se jeho příznivější dopad na poptávku musí posuzovat zároveň s rozpočtovými náklady.",
        "", "## Kontroly a omezení","",
        "Kontrolní testy: nulová automatizace bez UBI má nulové změny; 100% vznik náhradních pozic eliminuje strukturální propad v A; párová identita práce a pracovních hodin, fiskální identita, společný rok 0, nepřekročení disponibilního zisku a roční cena UBI prošly.",
        "Model zatím neuvažuje kapitálové vlastnictví v detailu, dluhové úroky, vývoz, investiční poptávku, produktivitu, cenové změny, změnu počtu obyvatel, rozdílné mzdy nových pozic, zisky mimo modelovanou domácí poptávku ani interakce se stávajícími dávkami. Příspěvek na zisk je zjednodušený; dividendová platba není totéž co nová daň. Záporné dodatečné zisky nemají modelovaný daňový kredit. Pro kalibraci potřebujeme empirické hodnoty a ověření vztahů, nikoli jen další volbu předpokladů.",
        "", "Citlivost je v citlivost_rok10.csv. Po změně parametry.json lze skript znovu spustit: python3 simulace.py; tabulky se přepočítají. Text původních předpokladů je nutné náležitě upravit podle nové konfigurace."]
    (root/"README.md").write_text("\n".join(markdown)+"\n",encoding="utf8")
    print("\n".join(markdown[markdown.index("## Výsledky (na 1 000 obyvatel, peněžní částky mil. Kč za rok)"):markdown.index("## Kontroly a omezení")]))
    print("SENSITIVITY"); 
    for r in sensitivity:
        if r["scenario"] in ("A","C"):
            print(r["varianta"],r["scenario"],round(r["unemployed"],1),round(r["turnover_change_pct"],2),round(r["change_vs_baseline"]/1e6,2),round(r["technology_dividend"]/1e6,2))
if __name__=="__main__":main()
