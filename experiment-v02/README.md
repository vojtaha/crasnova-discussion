# CRASNOVA 0.2 – integrace základního příjmu a dosavadních dávek

Výzkumný experiment pro veřejnou diskusi, 30.12.2026. Původní [verze 0.1](../experiment/) zůstává dostupná.

Pokud příjmová dávka D nahrazuje běžné životní příjmy, doplatek = max(0, D − základní příjem U). Celkem člověk dostane max(D,U). Tento princip nesmí plošně odstraňovat individuální podporu specifických potřeb (péče, kompenzace postižení, mimořádné náklady bydlení apod.). Důchodové nároky vyžadují zvláštní řešení a zachování dosavadní celkové výše. U mateřství musí být zohledněn účel náhrady mzdy.

Použita původní metodika dynamického experimentu, v C hrubá dávka všeobecně 5 000 Kč/měsíc beze změny dalších dávek. Nová D integruje nově nezaměstnané: z hypotetické dávky 12 000 Kč zbývá 7 000 Kč doplatku. Při U >= 12 000 Kč doplatek v tomto modelu zaniká. Při stejné celkové výši nahrazované části zůstává stejná míra spotřeby.

Varianty D0/D50/D100 simulují navíc 0/50/100 % referenčního počtu důchodců (ČSSZ: 2 829 884 příjemců v ČR k 31.12.2025, ČSÚ: 10 915 800 obyvatel). Pro započitatelný podíl příjemců je modelově uvažováno překrytí nejvýše prvních 5 000 Kč důchodu měsíčně, celkový důchod se nesnižuje. D100 je horní ilustrativní strop závislý na výši a soubězích důchodů a na počtu obyvatel během roku, nikoli odhad realizovatelných úspor. Důchodci a noví nezaměstnaní v tomto zjednodušeném experimentu nepřekrývají skupiny. Pro všechny varianty původní výše ostatních dávek a výdajů zůstává zachována.

Nezahrnuje plošný překryv příspěvků na bydlení, mateřství, rodičovství, péči nebo invaliditu mimo modelovaný důchod. Pro další test jsou nutné distribuční údaje po domácnostech, souběhy, zvláštní potřeby a právní pravidla; celkové výdaje na dávky nelze mechanicky považovat za úsporu. Částka odpočitatelná z existujících penzí se zároveň odčítá od nového dodatečného příjmu domácností, nikoli jen z veřejných výdajů.

## Rok 10, 1 000 obyvatel (mil. Kč/rok)

| Varianta | Bez práce | Překryv dávek a penzí | Obrat | Saldo | Rozdíl proti aditivní C |
|---|---:|---:|---:|---:|---:|
| A | 99,7 | 0,00 | 180,91 | -48,16 | 30,51 |
| B | 0,0 | 0,00 | 168,21 | -37,47 | 41,20 |
| C_aditivni | 69,9 | 0,00 | 228,14 | -78,67 | 0,00 |
| D0 | 71,7 | 4,30 | 224,80 | -75,58 | 3,10 |
| D50 | 75,7 | 12,32 | 218,49 | -70,03 | 8,64 |
| D100 | 79,7 | 20,33 | 212,18 | -64,48 | 14,19 |

Zdroj počtu důchodců: https://www-in.cssz.cz/documents/20143/2955053/4%20Ukazatele%20prosinec%202025.pdf/9a7180f1-5f7f-62e7-90d8-8347378ed72c#page=2
Zdroj populace: https://csu.gov.cz/statistika/souhrnna-data-o-ceske-republice
Fiskální základ: dříve ověřený Fiskální výhled MF ČR, listopad 2026, tabulky A.1, A.3.
Kontroly: původní výpočty A/B/C reprodukovány, rozpočtová identita, neexistence záporných doplatků, nulový cíl a hranice hypotetické dávky ověřeny.
Opakování: python3 -B simulace.py

## Správní náklady jako další výzkumný směr

MF ČR uvádí výdaje na správu důchodového pojištění 6,1 mld. Kč v roce 2025: https://mf.gov.cz/cs/rozpoctova-politika/statni-rozpocet/hospodareni-systemu-duchodoveho-pojisten (poznámka k tabulce). Jde pouze o náklady správy důchodového systému, nikoliv součet všech administrativních nákladů sociálního systému.

Testovaná hypotéza čisté úspory 10 %, 30 %, 50 % by znamenala 0,61 / 1,83 / 3,05 mld. Kč ročně v celé ČR. Nejde o předpokládanou skutečnou úsporu: čisté úspory je nutné počítat po odečtení IT, ověřování, odvolání, přechodových nákladů a financování nezbytných individuálních příplatků. Část uvolněné kapacity lze přesunout do pomoci lidem a rekvalifikací, což není okamžitá peněžní úspora. Model 0.2 administrativní úspory NEZAHRNUJE v hlavním výsledku; samostatný spravni_citlivost.csv ukazuje jen mechanický vliv zvolených čistých úspor na rok 10. Další měřítka: počet žádostí, hodin občanů, délka řízení, chybovost, odvolání, dostupnost péče.


## English summary

**Version 0.2 — integration of basic income and existing income-replacement benefits**

This is an illustrative, reproducible experiment, not a forecast or proof of financial viability. If an existing income-replacement payment is D and basic income is U, the residual payment is max(0, D−U), preserving at least the previous total. Disability-related additional costs, care, individual housing needs, maternity wage replacement and earned pension rights require separate safeguards.

Scenario C pays CZK 5,000 per resident per month on top of existing payments. D0 offsets the hypothetical CZK 12,000 monthly benefit for newly unemployed recipients; D50 and D100 additionally model the first CZK 5,000 of pensions for 50% or 100% of the historical resident pension-recipient proxy. D100 is an illustrative upper-bound assumption, not a forecast of savings. Actual eligibility, overlapping payments, pension amounts and population dynamics require microdata. The model also offsets the additional household income, so fiscal improvements are not equal to the gross offsets.

Year 10, per 1,000 residents, in millions of CZK per year: the fiscal deficit is 78.67 in C, 75.58 in D0, 70.03 in D50 and 64.48 in D100. D100 improves the balance by 14.19 relative to C but does not close the deficit. The underlying demand and behavioural assumptions are hypothetical.

The Ministry of Finance reports CZK 6.1 billion in 2025 pension-insurance administration expenditure (source above). A hypothetical 10/30/50% *net* saving would amount to 0.61/1.83/3.05 billion nationwide. This separate static sensitivity is not part of the main model and is not an estimate of actual achievable savings. Reduced application burden and processing time are important alongside net public expenditure. Transition costs, IT, appeals, verification and individual supplements must be accounted for. Redeployed staff are not automatically a cash saving.

Run `python3 -B simulace.py` from this folder to regenerate the four result files, without rewriting this bilingual documentation. Inputs are in `parametry.json`. All monetary amounts are modelled in CZK; no external Python packages or network access are required. The model and documentation were developed with AI assistance; numerical outputs were generated by Python and consistency checks. We welcome criticism of the assumptions and alternative data.
