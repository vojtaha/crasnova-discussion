# CRASNOVA: robotizace, fiskální stabilita a technologická dividenda

**Pracovní diskusní zpráva v0.1 | 1. ledna 2027 | Česká republika (referenční rámec)**

> Tato zpráva je otevřeným návrhem k odborné kritice. Výsledky níže jsou reprodukcí hypotetického experimentu, nikoli odhadem vývoje české ekonomiky, doporučením konkrétní sazby daně ani důkazem nevyhnutelného kolapsu stávajícího systému.

## 1. Výzkumná otázka

Automatizace může za určitých podmínek zvýšit objem produkce a snížit potřebu lidské práce. Pokud přitom klesne zaměstnanost a mzdy a nevzniknou alternativní pracovní místa nebo příjmy veřejných rozpočtů, může se zhoršit rovnováha mezi příjmy z práce a sociálními výdaji. Vyšší firemní zisky, spotřeba, vznik nových profesí a investice mohou tento efekt kompenzovat; jejich skutečná velikost zatím není určena.

CRASNOVA zkoumá, zda lze kombinací příjmových zdrojů veřejného fondu zároveň stabilizovat veřejné finance, zkracovat pracovní dobu, rozvíjet veřejné spoluvlastnictví vedle soukromého kapitálu a postupně financovat nepodmíněný základní příjem (NZP).

Pracovní hypotéza: podíl společnosti na skutečně realizovaném čistém výnosu automatizace může zmírnit fiskální a sociální rizika technologického přechodu. Hypotéza musí obstát i v nepříznivých scénářích.

## 2. Empirické ukotvení a hranice srovnání

| Ukazatel | Hodnota | Status |
|---|---:|---|
| Průměrné roční spotřební výdaje na osobu (2025) | 216 214 Kč (18 018 Kč/měsíc) | ČSÚ [1] |
| Hranice příjmové chudoby jednotlivce (šetření 2025, příjmy 2024) | 19 090 Kč/měsíc | ČSÚ [2] |
| Životní minimum jednotlivce od 1. 10. 2026 | 5 500 Kč/měsíc, bez bydlení | zákon [3] |
| Standardní sazba daně z příjmů právnických osob | 21 % | Finanční správa [4] |
| Cílový NZP na dospělého | 20 000 Kč/měsíc | pracovní předpoklad |
| 1 normohodina (NH) | 250 Kč | ilustrativní účetní přepočet, ne tržní kurz |

Hranice chudoby je relativní příjmový ukazatel, nikoli ocenění nezbytného spotřebního koše. Cílový NZP 20 000 Kč (80 NH) je proto testovací parametr v cenách roku 2025, nikoli ověřená univerzální částka pro důstojné živobytí.

Dřívější interní fiskální reference ČR 2025 / 1 000 obyvatel byla pouze normalizovaným referenčním scénářem, zatímco výrobní experiment představuje 100 dospělých osob. Jejich salda nelze bez harmonizace populace, daňových základů, výdajů a jednotek přímo srovnávat. Zde se národní fiskální výsledek nepoužívá jako kalibrace podniku.

## 3. Parametry experimentu

| Veličina | Modelová hodnota |
|---|---:|
| Výchozí zaměstnanci a příjemci NZP | 100 osob |
| Hrubá / čistá měsíční mzda | 51 500 / 40 370 Kč |
| Náklady zaměstnavatele na zaměstnance | 68 907 Kč/měsíc |
| Daně a pojistné (zaměstnavatel + zaměstnanec) | 28 537 Kč/měsíc |
| Provoz zaměstnance / robota | 42,5 / 168 h týdně na začátku |
| Relativní hodinový výkon robot : člověk | 1 : 1 |
| Robotizace | 2 pracovní místa nahrazena za rok, 30 let |
| Pracovní doba zbývajících zaměstnanců | postupně 42,5 → 30 h týdně, měsíční mzda zachována |
| Výchozí / maximální veřejný podíl | 0 / 50 % |
| Modelová cena 100 % podniku | 100 mil. Kč ve stálých cenách |
| Dodatečný zisk před odvody a daní | 1,5 × mzdové úspory |
| Odvod z mzdových úspor / dodatečného zisku po dani | 20 % / 20 % |
| Výplata zbývajícího zisku | 80 %; veřejný fond dostává vlastnický podíl |
| Alokace volných prostředků | až 50 % nákup podílů, nejméně 10 % rezerva |
| Maximální roční zvýšení veřejného podílu | 2 procentní body |

Mzda je zaokrouhlený modelový vstup, ne tvrzení o přesné celoroční mzdě českého průmyslu. Náklady a odvody jsou odvozené z reprezentativního stylizovaného mzdového příkladu. Pracuje se s pevnou skupinou 100 dospělých, bez migrace, stárnutí, nových pracovních míst a dalších daní. Rozvrh 8,5 h × 5 dní je předpoklad dostupného času, nikoli údaj o zákonné čisté pracovní době; zanedbává přestávky, dovolené a odstávky.

### Výrobní kapacita

Pro rok t ∈ [0,30] je počet robotů r = 2t a počet zaměstnanců 100 − r. Při týdenní době h(t) = 42,5 − 12,5t/30 činí relativní kapacita:

```
Q(t) = [(100 − r) × h(t) + r × 168] / (100 × 42,5)
```

Při neměnné pracovní době 42,5 h odpovídají 20/40/60 % robotizace postupně asi 159/218/277 % původní kapacity. Po zkrácení lidské pracovní doby na 30 h činí konečná kapacita 265,4 %. Není to skutečná výroba, prodej ani zisk: chybí omezení poptávkou, technologií, zásobováním i servisními odstávkami.

![Pracovní doba a teoretická kapacita](grafy/04_pracovni_doba_a_kapacita.png)

## 4. Mechanismus – bez dvojího započítání zisku

Roční mzdové úspory S = 826 884 × r a ušlé veřejné odvody L = 342 444 × r. Dodatečný zisk P = k × S je hypotetická veličina, která už obsahuje mzdové úspory a čistý efekt vyššího odbytu po dodatečných nákladech. Nepřičítáme S podruhé. Zkrácení pracovní doby nepřináší v modelu nové mzdové úspory.

```
A = min(0,20 × S, P)                # odvod z úspor
T = 0,21 × (P − A)                  # stylizovaná dodatečná firemní daň
B = 0,20 × (P − A − T)              # nový odvod ze zisku
C = 0,80 × v × (P − A − T − B)      # dividenda veřejného vlastníka
R = A + T + B + C                   # dodatečné veřejné příjmy
```

v je veřejný podíl na začátku roku. Daňová odčitatelnost A a pořadí odvodů jsou pouze modelová účetní konvence; žádná nová daň není platným právem. R zahrnuje běžnou dodatečnou firemní daň, takže ji nelze ještě jednou započíst do technologické dividendy. Přesměrování daňových příjmů je posuzováno na konsolidované úrovni veřejných rozpočtů, nikoli jako automatický vznik samostatného fondu.

Model dále předpokládá dvě nové nezaměstnané osoby ročně a žádné opětovné zaměstnání. Pro nové nezaměstnané se používá stylizovaná pětiměsíční podpora podle referenčních sazeb roku 2026 (80/80/50/50/40 % čisté mzdy) [5]. Ve zbytku roku a v následujících letech je hypotetická dávka 5 000 Kč/měsíc, nikoliv český právní nárok. Pro měsíční NZP x se dávka dorovná pouze o kladný rozdíl proti x. Pro r > 0 tedy:

```
D(x) = 2 × [2 max(32 296 − x, 0) + 2 max(20 185 − x, 0)
             + max(16 148 − x, 0)]
       + [12(r − 2) + 14] × max(5 000 − x, 0)
```

Volný přebytek po zachování původních odvodů a modelovaných stávajících dávek je F = R − L − D(0). Případné předchozí schodky mají přednost před novými odkupy. Z kladného zbytku se nakupují podíly do 50 % přebytku, nejvýše za cenu 2 procentních bodů podniku za rok a do celkového podílu 50 %. Zbývající prostředky financují NZP a rezervu (minimální přírůstek 10 % z volných prostředků). Roční výdaj na NZP je 1 200 × x. Výplata je omezena cílovou trajektorií 20 000 × t/30. Saldo zahrnuje i odkup a zůstává ve fondu; záporné kumulované saldo představuje nekrytou potřebu financování, ne rezervu. Odkup probíhá dobrovolně za modelovou cenu; příjem z nového podílu až následující rok.

## 5. Výsledky třicetileté transformace (základní varianta)

![Robotizace a veřejné vlastnictví](grafy/01_transformace.png)

| Rok | Zaměstnanci | Roboti | Veřejný podíl (konec roku) | NZP Kč/os./měs. | Pracovní doba h/týden |
|---:|---:|---:|---:|---:|---:|
| 0 | 100 | 0 | 0 % | 0 | 42,5 |
| 5 | 90 | 10 | 2,0 % | 540 | 40,4 |
| 10 | 80 | 20 | 8,8 % | 1 555 | 38,3 |
| 15 | 70 | 30 | 18,8 % | 5 312 | 36,3 |
| 20 | 60 | 40 | 28,8 % | 9 350 | 34,2 |
| 25 | 50 | 50 | 38,8 % | 14 209 | 32,1 |
| 30 | 40 | 60 | 48,8 % | 19 885 | 30,0 |

### Fiskální bilance ve 30. roce (mil. Kč/rok)

Obě varianty mají stejný hypotetický dodatečný zisk 74,42 mil. Kč a stejný výpadek příjmu z lidské práce. Referenční sloupec nemá nové odvody ani veřejný podíl; nejde o úplný rozpočet státu.

| Položka | Bez nových mechanismů | CRASNOVA |
|---|---:|---:|
| Dodatečné veřejné příjmy | 15,63 | 48,92 |
| Výpadek daní a pojistného | −20,55 | −20,55 |
| Modelované dávky / dorovnání | −3,79 | −0,05 |
| Výplata NZP | 0 | −23,86 |
| Nákup veřejného majetku | 0 | −2,00 |
| **Dodatečné saldo** | **−8,71** | **+2,46** |

Výchozí podnik není zadluženým státem; tabulka porovnává změny vybraných veřejných toků proti výchozí situaci. Po 30 letech činí kumulované finanční rezervy základní varianty 28,21 mil. Kč a pořizovací náklady na veřejný podíl 48,79 mil. Kč. Nejde o ocenění tohoto podílu k tržnímu datu. NZP dosahuje 99,4 % cíle; výše výplaty je mírně omezena pravidlem pro tvorbu rezerv.

![Rezerva a investice do podílů](grafy/03_rezervy_a_majetek.png)

## 6. Citlivost a možnost neúspěchu

![Citlivost základního příjmu](grafy/02_prijem_a_citlivost.png)

| Varianta | NZP ve 30. roce | Veřejný podíl |
|---|---:|---:|
| k = 1,0 | 129 Kč | 0,08 % |
| k = 1,5, základ | 19 885 Kč | 48,79 % |
| k = 2,0 | 20 000 Kč (strop) | 50,00 % |
| k = 1,5, cena podniku 200 mil. Kč | 15 965 Kč | 39,69 % |
| k = 1,5, cena roste lineárně ze 100 na 200 mil. Kč | 17 526 Kč | 46,03 % |

Při k = 1,0 model během přechodu vyžaduje externí financování maximálně přibližně 1,36 mil. Kč kumulovaného schodku, před úroky. Nejde tedy o robustně samofinancovatelnou variantu. Výsledek závisí na silném předpokladu realizovaného zisku a ceně/nabídce vlastnických podílů. Ani vysoká teoretická výrobní kapacita nezaručuje realizovaný zisk.

## 7. Sociální a metodické zásady

- Cílem je růst kupní síly NZP, nikoli jen nominální částky. Běžné dávky lze rušit až tehdy, když nový příjem skutečně pokrývá jejich funkci. Zohlednit je nutné náklady na bydlení, složení domácnosti, děti, invaliditu, péči a mimořádné potřeby; nelze je pokládat za jednotné.
- U veřejného vlastnictví se předpokládá dobrovolná transakce a transparentní správa. Veřejný fond podstupuje i podnikatelské riziko; vlastnický nákup není bezplatný a výplata dividend není zaručena.
- Chybí skutečná poptávka, cenová elasticita, kapitálové a servisní náklady, vývoj ziskovosti, daňová optimalizace, odliv kapitálu, úroky, vliv kratší pracovní doby, širší spotřeba a sektorové přesuny zaměstnanosti. Zisk P je pouze souhrnný předpoklad, nikoliv ověřený výpočet těchto nákladů.
- Fixní kupní cena podniku a dostupný počet podílů jsou silná zjednodušení. Tržní cena může růst s očekávaným ziskem. Daňová základna ze zisku je stylizovaná a neobsahuje odpočty ani daň z výplat dividend.
- Simulace neobsahuje všechny veřejné služby ani všechny ekonomické subjekty. Z výsledku nelze přímo vyvodit finanční proveditelnost NZP pro ČR nebo tvrdit, že masová robotizace nutně způsobí ekonomický kolaps.

## 8. Otázky pro odbornou diskusi

1. Jak empiricky měřit čistý přírůstkový zisk z automatizace a oddělit jej od růstu cen a běžné produktivity?
2. Jaké rozdělení odvodů a veřejného vlastnictví nejlépe vyvažuje příjmy fondu a motivaci k investicím?
3. Jak ocenit veřejné podíly, zajistit dobrovolnou účast a zabránit dvojímu započtení daní a dividend?
4. Jak modelovat sociální dávky a spotřební koše tak, aby NZP nikoho nezbavil nezbytné podpory?
5. Jak otestovat reálný vývoj při nižší poptávce, recesi, dražší energii a vzniku nových pracovních míst?

**Navrhovaný další krok:** revize metodiky a samostatná sektorová studie ČR. Nejdříve ověřit vstupy, citlivost a rozpočtové vazby; teprve poté zobecňovat závěry.

## 9. Zdroje a reprodukce

[1] ČSÚ, [Statistika rodinných účtů](https://csu.gov.cz/statistika-rodinnych-uctu), data za 2025.  
[2] ČSÚ, [Příjmová chudoba postihuje i zaměstnané](https://statistikaamy.csu.gov.cz/prijmova-chudoba-postihuje-i-zamestnane), šetření 2025.  
[3] [Zákon č. 110/2006 Sb. o životním a existenčním minimu](https://e-sbirka.gov.cz/sb/2006/110?odkazId=39021081), znění od října 2026.  
[4] Finanční správa, [Popis daňového systému](https://financnisprava.gov.cz/cs/dane/danovy-system-cr/popis-systemu).  
[5] Úřad práce ČR, [Co dělat při ztrátě zaměstnání](https://mpsv.gov.cz/up-cz/co-delat-pri-ztrate-zamestnani), referenční pravidla roku 2026. Nejde o model budoucí legislativy; sazby byly ponechány z původního experimentu.

Soubor `model.py` reprodukuje výpočty a grafy pomocí Pythonu 3 a Matplotlib. `vysledky.csv` obsahuje základní roční výsledky. Spuštění: `python model.py`. Přiložené grafy se vykreslí po vložení dokumentu a adresáře `grafy/` do stejné složky repozitáře; případně je v GitHub Discussion připojte ručně. Základní scénář a originální data CRASNOVA Manager nebyly měněny.

*CRASNOVA — otevřená diskuse a pozvání k odborné oponentuře.*