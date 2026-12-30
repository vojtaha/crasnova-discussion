# CRASNOVA – dynamický experiment 0.1 (30. 12. 2026)

Jde o hypotetický zátěžový test, nikoli odhad skutečného českého trhu práce. Popis níže dokumentuje původní konfiguraci; aktuální parametry konkrétního běhu jsou vždy uloženy ve vysledky.json. Rok 0 = společný výchozí stav. Veškeré částky jsou v konstantních Kč výchozího roku.

## Výchozí předpoklady

- 1000 obyvatel, 500 počátečních ekvivalentů plného úvazku (FTE), mzda čistá 30,000 Kč/měsíc a modelové příjmy veřejných rozpočtů z práce 18,000 Kč/FTE/měsíc.
- Každý rok automatizace nahradí 3 % z dosud nenahrazené původní práce; nové pozice vykompenzují 30 % takto ztracené práce. Vznik nových pozic není dvojitě přičtený.
- Dávka 12 000 Kč na dodatečně nezaměstnaného měsíčně (hypotéza, nikoli zákonná sazba). Jiné existující příjmy a výdaje zůstávají konstantní.
- Spotřeba 85 % čistých mezd, 95 % dávek, 90 % nového základního příjmu. Ostatní spotřeba 90 mil. Kč/rok. Domácí obrat = 80 % spotřeby. Změna domácího obratu působí s ročním zpožděním na potřebnou práci (elasticita 0,30).
- Marginální efektivní nepřímá daň z domácího obratu 12 %. Technologické provozní a anualizované kapitálové náklady 35 % strukturální úspory práce. Modelová příspěvková marže 25 % z obratu po nepřímé dani a daň z kladného dodatečného zisku 20 %. V C je 40 % čistého dodatečného technologického zisku odvedeno veřejnému fondu. Záporný poptávkový efekt snižuje výnos; kladné zisky ze zvýšené poptávky do dividendy nezapočítáváme, protože by se tím mohl nezajištěný transfer zdánlivě financovat sám.
- Fiskální rámec: dříve uložená reference ČR 2025 na 1 000 obyvatel; výchozí příjmy 323,11 mil. Kč, výdaje 340,06 mil. Kč. K těmto základům přičítáme pouze změny. Statistická data zde znovu neověřujeme; všechny ostatní vstupy jsou hypotetické.

## Scénáře

A: pracovní místa klesají podle automatizace, vzniku nových pracovních míst a poptávky. Nově nezaměstnaní mají dávku.
B: stejný FTE požadavek je rozdělen mezi původní pracovníky; mzda úměrně klesá s hodinami, žádná veřejná kompenzace mzdy. Nepředpokládáme automatické zachování kupní síly.
C: stejné pravidlo pro FTE a nezaměstnanost jako A, plus 5 000 Kč/os./měsíc včetně dětí od roku 1 a dodatečný odvod ze zisku. Příjem je zatím modelován bez nahrazení stávajících dávek. Schodek vyjadřuje nezajištěné financování; nejedná se o samofinancovaný systém.

## Výsledky (na 1 000 obyvatel, peněžní částky mil. Kč za rok)

| Scénář | Rok | Zaměstnaní | Nezam. | h/měs. | Příjmy domácností* | Domácí obrat | Dodatečné dávky | Dividenda | Saldo veřejných financí |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|A|0|500,0|0,0|160,0|180,00|194,40|0,00|0,00|-16,95|
|A|1|489,5|10,5|160,0|177,73|192,98|1,51|0,00|-20,17|
|A|5|446,5|53,5|160,0|168,44|187,16|7,71|0,00|-33,70|
|A|10|400,3|99,7|160,0|158,47|180,91|14,35|0,00|-48,16|
|B|0|500,0|0,0|160,0|180,00|194,40|0,00|0,00|-16,95|
|B|1|500,0|0,0|156,6|176,22|191,83|0,00|0,00|-18,85|
|B|5|500,0|0,0|141,7|159,37|180,37|0,00|0,00|-27,92|
|B|10|500,0|0,0|125,8|141,49|168,21|0,00|0,00|-37,47|
|C|0|500,0|0,0|160,0|180,00|194,40|0,00|0,00|-16,95|
|C|1|489,5|10,5|160,0|237,73|236,18|1,51|1,26|-71,83|
|C|5|479,7|20,3|160,0|235,62|234,85|2,92|5,92|-68,00|
|C|10|430,1|69,9|160,0|224,91|228,14|10,06|11,01|-78,67|

* Sledované čisté mzdy a nové dávky včetně UBI; konstantní ostatní příjmy nejsou součástí tohoto ukazatele. Pracující/nezaměstnaní jsou modelové očekávané počty, ne celé konkrétní osoby.

## Interpretace

- A, 10. rok: proti stejnému fiskálnímu základu dodatečné zhoršení 31,21 mil. Kč za rok; kumulativně 178,64 mil. Kč za roky 1–10 (bez úroků). Pokles obratu 6,9 %.
- B, 10. rok: 125,8 h/měsíc na původního pracovníka; sdílení práce bez doplatku mzdy samo nezaručí poptávku.
- C, 10. rok: dodatečná technologická dividenda 11,01 mil. Kč z cílových 60,00 mil. Kč ročně. Zbytek je nekrytý dividendou; rozdíl není totéž co celkový fiskální schodek.
Výsledky nejsou důkazem nadřazenosti modelu C. C obsahuje dodatečný transfer financovaný zčásti schodkem, proto se jeho příznivější dopad na poptávku musí posuzovat zároveň s rozpočtovými náklady.

## Kontroly a omezení

Kontrolní testy: nulová automatizace bez UBI má nulové změny; 100% vznik náhradních pozic eliminuje strukturální propad v A; párová identita práce a pracovních hodin, fiskální identita, společný rok 0, nepřekročení disponibilního zisku a roční cena UBI prošly.
Model zatím neuvažuje kapitálové vlastnictví v detailu, dluhové úroky, vývoz, investiční poptávku, produktivitu, cenové změny, změnu počtu obyvatel, rozdílné mzdy nových pozic, zisky mimo modelovanou domácí poptávku ani interakce se stávajícími dávkami. Příspěvek na zisk je zjednodušený; dividendová platba není totéž co nová daň. Záporné dodatečné zisky nemají modelovaný daňový kredit. Pro kalibraci potřebujeme empirické hodnoty a ověření vztahů, nikoli jen další volbu předpokladů.

Citlivost je v citlivost_rok10.csv. Po změně parametry.json lze skript znovu spustit: python3 simulace.py; tabulky se přepočítají. Text původních předpokladů je nutné náležitě upravit podle nové konfigurace.
