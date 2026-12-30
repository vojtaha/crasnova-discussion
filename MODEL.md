# Model notes | Poznámky k modelu

## Scope and baseline

The dynamic experiment compares three hypothetical responses to automation over ten years in a population of 1,000 residents with 500 initial full-time equivalents (FTE). Year 0 is shared. Amounts are in constant baseline Czech koruna (CZK); all non-fiscal inputs are hypotheses, not calibrated Czech statistics. The general-government baseline uses the Czech Ministry of Finance November 2026 Fiscal Outlook, tables A.1 and A.3 (2025 figures), and the Czech Statistical Office population (10,915,800 at year-end 2025). The rescaled baseline is CZK 323.11m yearly revenue and 340.06m expenditure, approximately CZK 16.95m deficit. Sources are linked in both discussion papers.

### Original configuration

| Parameter | Value | Meaning |
|---|---:|---|
| Baseline labour force | 500 FTE | Starting group |
| Net monthly wage | CZK 30,000 | Fixed per full-time worker |
| Public payroll receipts | CZK 18,000 | Per FTE per month; assumption |
| Additional unemployment benefit | CZK 12,000 | Per newly unemployed per month; assumption |
| Gross technological displacement | 3%/year | Remaining original work |
| Replacement jobs | 30% | Share of gross displaced FTE offset |
| Demand/employment elasticity | 0.30 | Lagged demand change |
| Spending from wages / benefits / UBI | 85% / 95% / 90% | Assumed marginal consumption rates |
| Other spending | CZK 90m/year | Constant |
| Domestic share | 80% | Domestic turnover proxy |
| Indirect tax rate | 12% | Effective marginal rate, not statutory |
| Technology costs | 35% | Share of gross structural labour cost savings |
| Incremental contribution margin | 25% | Turnover excluding indirect tax |
| Profit tax | 20% | Modelled on positive incremental profit |
| Dividend share | 40% | Eligible after-tax technology profit |
| Basic income (C only) | CZK 5,000/month | Every resident, including children |

### Scenarios and accounting

A: no new policy; B: work-sharing with earnings proportional to hours; C: basic income plus technological dividend without replacing existing benefits. In B, maintaining employment within the initial group is a design assumption, not an observed result. The model caps FTE at the starting group. Technology cost savings exclude demand-driven job losses. The dividend excludes positive demand-induced profit to avoid crediting a deficit-funded transfer with technological savings. Only changes from the baseline are added to public revenues/expenditures. The full payment in C is assumed even when financing is insufficient; the resulting deficit is reported, not treated as secured funding.

### CSV column guide / Význam sloupců

| Column | English meaning | Význam česky |
|---|---|---|
| scenario | A, B or C | Varianta A, B nebo C |
| year | Year 0 through 10 | Rok 0–10 |
| fte | Full-time-equivalent employment | Objem práce v plných úvazcích |
| employed | Modelled employed persons | Modelový počet zaměstnaných |
| unemployed | Additional unemployed persons | Dodatečně nezaměstnaní |
| hours_month | Monthly working hours | Hodiny práce měsíčně |
| household_income | Tracked net wages plus new benefits and UBI | Sledované čisté mzdy a nové dávky včetně UBI |
| domestic_turnover | Domestic consumer turnover proxy (CZK/year) | Modelový domácí spotřební obrat (Kč/rok) |
| turnover_change_pct | % change vs baseline | % změna proti výchozímu stavu |
| payroll_delta | Change in payroll receipts | Změna příjmů z práce |
| indirect_delta | Change in indirect taxes | Změna nepřímých daní |
| extra_benefits | Additional unemployment payments | Dodatečné dávky na nezaměstnanost |
| ubi_cost | Annual UBI payment | Roční hrubý náklad UBI |
| technology_dividend | Net technology dividend to public fund | Technologická dividenda veřejného fondu |
| public_revenue | Total modelled public revenue | Celkové modelové veřejné příjmy |
| public_expenditure | Total modelled public expenditure | Celkové modelové veřejné výdaje |
| balance | Revenue minus expenditure | Saldo celkem |
| change_vs_baseline | Difference in annual balance against year 0 | Změna ročního salda proti roku 0 |
| cumulative_change | Sum of annual changes, no interest | Součet změn za období, bez úroků |

All monetary CSV results are annual CZK unless the field explicitly identifies a monthly value. The numbers represent averages or expected equivalents, not observed individuals.

## Limitations | Omezení

This is not a full macroeconomic model. It excludes monetary policy, inflation, international trade, migration, market clearing, a changing labour force, sector-specific productivity, debt interest, distributional differences in wages and household needs, and interactions with existing transfers. It must not be used as evidence that the suggested UBI is self-financing. The built-in tests verify program accounting and boundary conditions, not empirical validity. The parameters need independent review and calibration.

Nejde o úplný makroekonomický model. Nezahrnuje měnovou politiku, inflaci, mezinárodní obchod, migraci, rovnováhu trhů, proměnu velikosti pracovní síly, sektorovou produktivitu, úroky z dluhu, rozdíly v příjmech a potřebách domácností ani interakce se stávajícími dávkami. Nelze jej použít jako důkaz samofinancovatelnosti navrhovaného UBI. Kontrolní testy ověřují účetní rovnice a hraniční případy programu, nikoli empirickou platnost. Parametry je třeba nezávisle posoudit a kalibrovat.
