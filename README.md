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
- All 516 products count the same, whether the world trades $1 billion of it or $1 trillion. `world_exports_usd` is in the product-level file for anyone who wants to weight.
- Exports are valued in US dollars, so the count moves with exchange rates. The US led 164 products in 2000 and 63 in 2004; 71 of those 164 went to a European country, mostly Germany, often in products where the two were close. The dollar was strong in 2000 and 2001 and fell against the euro after that, which is the likely cause, though this repo does not test it. Read the long trend, not single years.
- Trade data before the 1980s is thinner for China and for the Soviet bloc.

For a measure closer to research, `data/aspi_critical_technology_leads.csv` records the headline counts from the Australian Strategic Policy Institute's Critical Technology Tracker: which country published the largest share of the top 10% most-cited papers in each of 64 technologies.

## Files

| file | what it holds |
|---|---|
| `data/products_led_by_year.csv` | Products led per year, by group and by single country, for manufactured goods and for all goods |
| `data/top_exporter_by_product_year.csv` | One row per product and year: top exporter, its share of world exports, the runner-up, and the Atlas complexity score |
| `data/products_led_by_complexity.csv` | The same count, split into four equal groups of products from simplest to most complex to make |
| `data/bairoch_1982_manufacturing_shares.csv` | Share of world manufacturing output, 1750 to 1980, typed in from Bairoch (1982), Tables 10 and 13 |
| `data/manufacturing_share_1750_2024.csv` | Bairoch to 1980, then World Bank manufacturing value added from the first year each country has data |
| `data/aspi_critical_technology_leads.csv` | Technologies led by the US and China, of 64, from ASPI |

The two halves of `manufacturing_share_1750_2024.csv` are different measures. Bairoch estimates physical output including handicrafts. The World Bank series is value added in current US dollars. The `source` column marks the break; do not read the join as one continuous line.

## Sources

- Harvard Growth Lab, Atlas of Economic Complexity, international trade data, SITC Rev. 2, 1962 to 2024. [doi:10.7910/DVN/H8SFD2](https://doi.org/10.7910/DVN/H8SFD2). CC0.
- Paul Bairoch, "International Industrialization Levels from 1750 to 1980", Journal of European Economic History 11 (1982). [PDF](https://jeeh.it/documents/5848/2-1982-international-industrialization-levels-from-1750-to-1980.pdf).
- World Bank, manufacturing value added in current US dollars, indicator [NV.IND.MANF.CD](https://data.worldbank.org/indicator/NV.IND.MANF.CD). CC BY 4.0. Government and international-agency data.
- Australian Strategic Policy Institute, [ASPI's two-decade Critical Technology Tracker](https://www.aspi.org.au/report/aspis-two-decade-critical-technology-tracker/) (2024).

## Reproduce

```sh
pip install pandas
sh scripts/fetch.sh                          # about 600 MB into raw/, no API key needed
python3 scripts/build_export_leaders.py
python3 scripts/build_manufacturing_share.py
```

## License

Scripts: MIT. Derived data: CC0, except the World Bank rows, which are CC BY 4.0.
