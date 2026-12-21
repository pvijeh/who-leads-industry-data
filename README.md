# Who leads which industry, 1750 to 2024

Data and scripts behind the petervijeh.com article on the claim that China "just copies".

The main result: in 1962 no manufactured product had China as its biggest exporter. In 2024, 338 of 516 did.

| year | United States | Europe | Japan | China | Rest of world |
|-----:|--------------:|-------:|------:|------:|--------------:|
| 1962 | 159 | 285 | 48 | 0 | 21 |
| 1970 | 126 | 285 | 63 | 0 | 39 |
| 1980 | 109 | 292 | 67 | 9 | 39 |
| 1990 | 76 | 286 | 67 | 20 | 67 |
| 2000 | 164 | 140 | 71 | 83 | 58 |
| 2010 | 57 | 161 | 39 | 211 | 48 |
| 2020 | 41 | 111 | 14 | 302 | 48 |
| 2024 | 45 | 77 | 7 | 338 | 49 |

Each number is a count of manufactured products for which a country in that group was the world's largest exporter that year.

## What is counted

- **Product**: one four-digit code in the SITC Revision 2 trade classification, for example "7810 passenger motor vehicles" or "8510 footwear". There are about 786 codes, of which 516 are manufactured goods. A product is not a whole industry. Cars are one code; so are umbrellas.
- **Manufactured goods**: SITC sections 5 to 8 (chemicals, materials-based manufactures, machinery and transport equipment, miscellaneous manufactures), leaving out division 68 (non-ferrous metals). This is the usual United Nations definition.
- **Leader**: the single country with the highest export value of that product in that year.
- **Europe**: 31 countries, each counted on its own and then added up: the 27 European Union members plus the United Kingdom, Switzerland, Norway and Iceland. The same 31 are used for every year, including years before the EU existed. Europe leads a product when any one of them is the top exporter; their exports are not pooled.
- **China**: mainland China only. Hong Kong, Macao and Taiwan are separate rows in the source and fall under "Rest of world".

## What this does not show

- It measures exports, not invention. A country can be the top exporter of a product that was designed elsewhere, and assembled from imported parts. The export value is the gross value of the shipment, not the value added in the country.
- A country that makes a lot for its own market and exports little (the United States in many products) scores low.
- Three of the 516 manufactured products have no recorded trade before 1976, so the totals for 1962 to 1975 are 513.
- All 516 products count the same, whether the world trades $1 billion of it or $1 trillion. `world_exports_usd` is in the product-level file for anyone who wants to weight.
- Exports are valued in US dollars, so the count moves with exchange rates. The US led 164 products in 2000 and 63 in 2004; 71 of those 164 went to a European country, mostly Germany, often in products where the two were close. The dollar was strong in 2000 and 2001 and fell against the euro after that, which is the likely cause, though this repo does not test it. Read the long trend, not single years.
- Trade data before the 1980s is thinner for China and for the Soviet bloc.

## Technical leadership: patents

Exports show who makes things. Patents are closer to who invents them. `scripts/build_patent_leaders.py` counts how many of the 35 technology fields used by the World Intellectual Property Organization (semiconductors, pharmaceuticals, engines, and so on) each country leads.

| year | Japan | United States | Europe | China | South Korea |
|-----:|------:|--------------:|-------:|------:|------------:|
| 1985 | 17 | 12 | 6 | 0 | 0 |
| 2000 | 16 | 18 | 1 | 0 | 0 |
| 2010 | 23 | 11 | 1 | 0 | 0 |
| 2021 | 21 | 10 | 0 | 4 | 0 |
| 2022 | 21 | 7 | 0 | 6 | 1 |

- A country leads a field when its inventors have more **IP5 patent families** in it than any other single country. An IP5 family is one invention filed in at least two patent offices, one of them among the five largest (US, Europe, Japan, South Korea, China). This leaves out patents filed only at home, which is where most Chinese filings are.
- Europe is again counted country by country, so it scores low: Germany is usually third or fourth in a field. The EU as one bloc had 19.5% of all families in 2021, more than the US (17.8%) or China (16.6%), and behind Japan (22.5%).
- China's share of all families went from 0.2% in 1985 to 1.1% in 2000 and 16.6% in 2021.
- 2022 is incomplete. Patents are published about 18 months after filing and the 2022 world total is 11% below 2021, so treat that row as provisional.
- A patent count says nothing about what a patent is worth.

For a measure closer to research, `data/aspi_critical_technology_leads.csv` records the headline counts from the Australian Strategic Policy Institute's Critical Technology Tracker: which country published the largest share of the top 10% most-cited papers in each of 64 technologies.

## Files

| file | what it holds |
|---|---|
| `data/products_led_by_year.csv` | Products led per year, by group and by single country, for manufactured goods and for all goods |
| `data/top_exporter_by_product_year.csv` | One row per product and year: top exporter, its share of world exports, the runner-up, and the Atlas complexity score |
| `data/products_led_by_complexity.csv` | The same count, split into four equal groups of products from simplest to most complex to make |
| `data/patent_fields_led_by_year.csv` | Technology fields led per year, of 35, by group |
| `data/top_patenting_country_by_field_year.csv` | One row per field and year: leading country, runner-up, family counts |
| `data/patent_family_share_all_fields.csv` | Share of all IP5 patent families per year for the US, China, Japan, Germany, South Korea and the EU |
| `data/patent_family_share_by_field_year.csv` | Share of IP5 patent families per field and year for the US, China, Japan, Germany and South Korea |
| `data/bairoch_1982_manufacturing_shares.csv` | Share of world manufacturing output, 1750 to 1980, typed in from Bairoch (1982), Tables 10 and 13 |
| `data/manufacturing_share_1750_2024.csv` | Bairoch to 1980, then World Bank manufacturing value added from the first year each country has data |
| `data/aspi_critical_technology_leads.csv` | Technologies led by the US and China, of 64, from ASPI |

The two halves of `manufacturing_share_1750_2024.csv` are different measures. Bairoch estimates physical output including handicrafts. The World Bank series is value added in current US dollars. The `source` column marks the break; do not read the join as one continuous line.

## Sources

- Harvard Growth Lab, Atlas of Economic Complexity, international trade data, SITC Rev. 2, 1962 to 2024. [doi:10.7910/DVN/H8SFD2](https://doi.org/10.7910/DVN/H8SFD2). CC0.
- Paul Bairoch, "International Industrialization Levels from 1750 to 1980", Journal of European Economic History 11 (1982). [PDF](https://jeeh.it/documents/5848/2-1982-international-industrialization-levels-from-1750-to-1980.pdf).
- OECD, [Patents by WIPO technology domains](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_PATENTS%40DF_PATENTS_WIPO&df[ag]=OECD.STI.PIE), IP5 patent families by inventor country and priority year, 1985 to 2022. International-agency data.
- World Bank, manufacturing value added in current US dollars, indicator [NV.IND.MANF.CD](https://data.worldbank.org/indicator/NV.IND.MANF.CD). CC BY 4.0. Government and international-agency data.
- Australian Strategic Policy Institute, [ASPI's two-decade Critical Technology Tracker](https://www.aspi.org.au/report/aspis-two-decade-critical-technology-tracker/) (2024).

## Reproduce

```sh
pip install pandas
sh scripts/fetch.sh                          # about 600 MB into raw/, no API key needed
python3 scripts/build_export_leaders.py
python3 scripts/build_manufacturing_share.py
python3 scripts/build_patent_leaders.py
```

## License

Scripts: MIT. Derived data: CC0, except the World Bank rows, which are CC BY 4.0.
