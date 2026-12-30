#!/usr/bin/env python3
"""CRASNOVA experiment 0.2: benefit integration, illustrative, not forecast."""
from pathlib import Path
import json
from dataclasses import replace, asdict
from model02 import Params,run,write_csv

root=Path(__file__).resolve().parent
config=json.loads((root/'parametry.json').read_text())
p=Params(**config['baseline'])
pop=config['population_CZ_2025']
pensioners=config['resident_pensioners_end_2025']
# This is a snapshot-based proxy; no assumption that all receive at least the UBI.
proxy=pensioners/pop*p.population
cap=config['assumed_pension_overlap_cap_month']
scenarios={'A':run(p,'A'),'B':run(p,'B'),'C_aditivni':run(p,'C')}
for label,share in [('D0',0),('D50',.5),('D100',1)]:
    scenarios[label]=run(p,'D',pensioners=proxy*share,pension_cap=cap)
rows=[]
for label,series in scenarios.items():
    for r in series: rows.append(dict(r,scenario=label))
write_csv(root/'vysledky.csv',rows)
sensitivity=[]
for amount in [0,2500,5000,7500,12000,15000]:
    for share in [0,.5,1]:
        q=replace(p,ubi_target=amount)
        r=run(q,'D',pensioners=proxy*share,pension_cap=cap)[-1]
        sensitivity.append(dict(ubi_month=amount,hypothetical_pension_overlap_share=share,**r))
write_csv(root/'citlivost_rok10.csv',sensitivity)
# Verify non-reduction for the simulated income replacement, expenditure identities and old scenario consistency.
for r in rows:
    assert r['extra_benefits']>=0
    assert abs(r['extra_benefits']+r['unemployment_overlap']-r['unemployment_gross'])<1e-5
    assert r['pension_overlap']>=0 and r['pension_overlap']+r['unemployment_overlap']<=r['ubi_cost']+1e-5
for amt in [0,2000,5000,12000,15000]:
    assert amt+max(0,12000-amt)==max(amt,12000)
    assert all(r['extra_benefits']==0 for r in run(replace(p,ubi_target=max(12000,amt)),'D'))
for k in ('A','B','C_aditivni'):
    ref=config['reference_year10'][k]
    for v in ['balance','unemployed','domestic_turnover','technology_dividend']:
        assert abs(scenarios[k][-1][v]-ref[v])<1e-5,(k,v)
assert abs(run(replace(p,ubi_target=0),'D',pensioners=proxy,pension_cap=cap)[-1]['balance']-run(replace(p,ubi_target=0),'C')[-1]['balance'])<1e-5
assert abs(run(replace(p,ubi_target=0,dividend_share=0),'D',pensioners=proxy,pension_cap=cap)[-1]['balance']-run(p,'A')[-1]['balance'])<1e-5
(root/'vysledky.json').write_text(json.dumps({'assumptions':config,'scenarios':scenarios,'sensitivity':sensitivity},ensure_ascii=False,indent=2)+'\n')
def m(x):return f'{x/1e6:.2f}'.replace('.',',')
def n(x):return f'{x:.1f}'.replace('.',',')
print('Modelové překrytí prvních 5 000 Kč na příjemce penze dle počtu 31.12.2025: ',round(proxy,2),'osob na 1 000; maximální statická hranice ČR (mld Kč/rok):',pensioners*cap*12/1e9)
report=['# CRASNOVA 0.2 – integrace základního příjmu a dosavadních dávek','',
        'Výzkumný experiment pro veřejnou diskusi, 30.12.2026. Původní verze 0.1 zůstává samostatně dostupná.','',
        'Pokud příjmová dávka D nahrazuje běžné životní příjmy, doplatek = max(0, D − základní příjem U). Celkem člověk dostane max(D,U). Tento princip nesmí plošně odstraňovat individuální podporu specifických potřeb (péče, kompenzace postižení, mimořádné náklady bydlení apod.). Důchodové nároky vyžadují zvláštní řešení a zachování dosavadní celkové výše. U mateřství musí být zohledněn účel náhrady mzdy.','',
        'Použita původní metodika dynamického experimentu, v C hrubá dávka všeobecně 5 000 Kč/měsíc beze změny dalších dávek. Nová D integruje nově nezaměstnané: z hypotetické dávky 12 000 Kč zbývá 7 000 Kč doplatku. Při U >= 12 000 Kč doplatek v tomto modelu zaniká. Při stejné celkové výši nahrazované části zůstává stejná míra spotřeby.','',
        'Varianty D0/D50/D100 simulují navíc 0/50/100 % referenčního počtu důchodců (ČSSZ: 2 829 884 příjemců v ČR k 31.12.2025, ČSÚ: 10 915 800 obyvatel). Pro započitatelný podíl příjemců je modelově uvažováno překrytí nejvýše prvních 5 000 Kč důchodu měsíčně, celkový důchod se nesnižuje. D100 je horní ilustrativní strop závislý na výši a soubězích důchodů a na počtu obyvatel během roku, nikoli odhad realizovatelných úspor. Důchodci a noví nezaměstnaní v tomto zjednodušeném experimentu nepřekrývají skupiny. Pro všechny varianty původní výše ostatních dávek a výdajů zůstává zachována.','',
        'Nezahrnuje plošný překryv příspěvků na bydlení, mateřství, rodičovství, péči nebo invaliditu mimo modelovaný důchod. Pro další test jsou nutné distribuční údaje po domácnostech, souběhy, zvláštní potřeby a právní pravidla; celkové výdaje na dávky nelze mechanicky považovat za úsporu. Částka odpočitatelná z existujících penzí se zároveň odčítá od nového dodatečného příjmu domácností, nikoli jen z veřejných výdajů.','',
        '## Rok 10, 1 000 obyvatel (mil. Kč/rok)', '',
        '| Varianta | Bez práce | Překryv dávek a penzí | Obrat | Saldo | Rozdíl proti additive C |',
        '|---|---:|---:|---:|---:|---:|']
for label,s in scenarios.items():
    r=s[-1]
    report.append(f"| {label} | {n(r['unemployed'])} | {m(r['pension_overlap']+r['unemployment_overlap'])} | {m(r['domestic_turnover'])} | {m(r['balance'])} | {m(r['balance']-scenarios['C_aditivni'][-1]['balance'])} |")
report += ['', 'Zdroj počtu důchodců: https://www-in.cssz.cz/documents/20143/2955053/4%20Ukazatele%20prosinec%202025.pdf/9a7180f1-5f7f-62e7-90d8-8347378ed72c#page=2', 'Zdroj populace: https://csu.gov.cz/statistika/souhrnna-data-o-ceske-republice', 'Fiskální základ: dříve ověřený Fiskální výhled MF ČR, listopad 2026, tabulky A.1, A.3.', 'Kontroly: původní výpočty A/B/C reprodukovány, rozpočtová identita, neexistence záporných doplatků, nulový cíl a hranice hypotetické dávky ověřeny.', 'Opakování: python3 -B simulace.py']

# Keep the bilingual public README intact on reruns.
# Administrative savings are a static sensitivity, not integrated in the main model.
admin_base=6100000000.0
admin_rows=[]
for pct in [0,10,30,50]:
    annual=admin_base*pct/100
    scaled=annual*p.population/pop
    admin_rows.append(dict(hypoteticky_podil_ciste_uspory_pct=pct,CR_Kc_rok=annual,Kc_rok_1000_obyvatel=scaled,D100_saldo_rok10_po_uspore_Kc=scenarios['D100'][-1]['balance']+scaled))
write_csv(root/'spravni_citlivost.csv', admin_rows)
print('\n'.join(report[report.index('## Rok 10, 1 000 obyvatel (mil. Kč/rok)'):]))
print('Sensitivity target + overlap share:')
for r in sensitivity: print(r['ubi_month'],r['hypothetical_pension_overlap_share'],round(r['balance']/1e6,2),round(r['domestic_turnover']/1e6,2),round(r['extra_benefits']/1e6,2))
