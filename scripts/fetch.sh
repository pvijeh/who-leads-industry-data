#!/bin/sh
# Downloads the raw inputs into raw/. Nothing here needs an API key.
set -e
mkdir -p raw && cd raw
DV=https://dataverse.harvard.edu/api/access/datafile
# Harvard Growth Lab, Atlas of Economic Complexity, SITC rev. 2 trade data (doi:10.7910/DVN/H8SFD2, CC0), 547 MB
curl -L "$DV/13685155" -o sitc_country_product_year_4.csv
curl -L "$DV/13685156" -o sitc_product_year_4.csv
curl -L "$DV/13685147" -o sitc_data_dictionary.csv
# Atlas classifications (doi:10.7910/DVN/3BAL1O, CC0)
curl -L "$DV/13438096" -o product_sitc.csv
curl -L "$DV/13809180" -o location_country.csv
# World Bank, manufacturing value added in current US$ (NV.IND.MANF.CD, CC BY 4.0)
curl -L "https://api.worldbank.org/v2/country/CHN;USA;JPN;DEU;GBR;EUU;WLD/indicator/NV.IND.MANF.CD?format=json&per_page=2000&date=1960:2025" \
  -o worldbank_manufacturing_value_added.json
# OECD, patents by WIPO technology field: IP5 patent families by inventor country and priority year (17 MB)
curl -L "https://sdmx.oecd.org/public/rest/data/OECD.STI.PIE,DSD_PATENTS@DF_PATENTS_WIPO,1.0/9P50_3.A.PF..PRIORITY.._Z.INVENTOR._Z.._Z?format=csvfile" \
  -H "Accept: application/vnd.sdmx.data+csv; charset=utf-8" -o oecd_ip5_families_by_wipo_field.csv
