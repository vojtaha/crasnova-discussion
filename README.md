# CRASNOVA | Discussion paper 0.1
## Latest experiment / Nejnovější experiment: 0.2 (30 December 2026)

- [Benefit integration and administrative sensitivity / Integrace dávek a správní úspory](experiment-v02/README.md)
- [Python model, parameters and results / Python model, parametry a výsledky](experiment-v02/)

The original 0.1 calculation below is retained for comparison. / Původní výpočet 0.1 níže zůstává pro srovnání.


**Choose your language / Vyberte jazyk**

- [English discussion paper](CRASNOVA_EN.md)
- [Český diskusní dokument](CRASNOVA_CZ.md)

This is a discussion version, not a peer-reviewed paper or a forecast. The authors of the concept are seeking constructive criticism; disagreement is welcome. Please give the specific assumption, equation, source or result you question, ideally proposing an alternative value or source.

Toto je diskusní verze, nikoli recenzovaný článek nebo prognóza. Vítáme věcné námitky; uveďte konkrétní předpoklad, rovnici, zdroj či výsledek, případně alternativní hodnotu nebo zdroj.

## Reproduce the illustrative calculation / Opakování výpočtu

Python 3 only; no external libraries or network required. / Stačí Python 3; bez dalších knihoven a síťového připojení.

```bash
cd experiment
python3 simulace.py
```

- `parametry.json`: editable assumptions / upravitelné předpoklady.
- `simulace.py`: full deterministic calculation and consistency checks / úplný deterministický výpočet a kontrolní testy.
- `vysledky.csv`: all scenarios and years (0–10), semicolon separator, Czech decimal comma / všechny scénáře a roky, středník a desetinná čárka.
- `citlivost_rok10.csv`: 27 scenario-sensitivity results / 27 výsledků citlivosti.
- `vysledky.json`: machine-readable results with parameters / strojově čitelná data a parametry.
- `README.md` within `experiment`: generated Czech report on the original experiment / česká zpráva generovaná skriptem.
- [Model notes / Poznámky k modelu](MODEL.md): assumptions, limitations, important column names.

The script rewrites the result files and its generated Czech report in the experiment directory. If changing inputs, use a copy and document the new configuration. / Skript přepíše výsledky a generovanou českou zprávu ve složce experimentu. Při změnách parametrů používejte kopii a dokumentujte novou konfiguraci.

The model is deliberately illustrative: the fiscal baseline uses historical Czech general-government data, while labour, technological and behavioural inputs are assumptions. No private personal data or production credentials are included.

Model je záměrně ilustrativní: fiskální základ vychází z historických údajů ČR, vstupy práce, technologií a chování jsou předpoklady. Balíček neobsahuje soukromé osobní údaje ani přístupové údaje.
