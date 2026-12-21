"""Count, for each year, how many of WIPO's 35 technology fields each country leads on patents.

A country leads a field when its inventors account for more IP5 patent families than any other
single country's. An IP5 patent family is one invention filed in at least two patent offices, one
of them among the five largest (US, Europe, Japan, Korea, China). That drops patents filed only at
home. Families are dated by first filing (priority year) and split by the inventor's country.

Source: OECD, Patents by WIPO technology domains (DSD_PATENTS@DF_PATENTS_WIPO).
"""
import pandas as pd
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_export_leaders import region

d = pd.read_csv("raw/oecd_ip5_families_by_wipo_field.csv", low_memory=False)

# All fields together: each country's share of the world total.
t = d[d.WIPO == "_T"].pivot(index="TIME_PERIOD", columns="REF_AREA", values="OBS_VALUE")
names = {"USA": "United States", "CHN": "China", "JPN": "Japan", "DEU": "Germany", "KOR": "South Korea",
         "EU27_2020": "European Union (27)"}
tot = (t[list(names)].div(t.W, axis=0) * 100).round(1).rename(columns=names)
tot.index.name = "year"
tot.reset_index().melt("year", var_name="country", value_name="share_pct").to_csv(
    "data/patent_family_share_all_fields.csv", index=False)

d = d[~d.REF_AREA.isin(["W", "OECD", "EU27_2020"]) & (d.WIPO != "_T")]
d = d.rename(columns={"TIME_PERIOD": "year", "REF_AREA": "iso3", "WIPO": "wipo_field", "OBS_VALUE": "families"})
d = d[["year", "wipo_field", "iso3", "families"]].sort_values(["year", "wipo_field", "families"], ascending=[True, True, False])
d["rank"] = d.groupby(["year", "wipo_field"]).cumcount() + 1
top = d[d["rank"] == 1].drop(columns="rank").rename(columns={"iso3": "leader_iso3", "families": "leader_families"})
second = d[d["rank"] == 2][["year", "wipo_field", "iso3", "families"]].rename(
    columns={"iso3": "runner_up_iso3", "families": "runner_up_families"})
top = top.merge(second, on=["year", "wipo_field"])
top["leader_region"] = top.leader_iso3.map(region)
top.to_csv("data/top_patenting_country_by_field_year.csv", index=False)

counts = top.groupby(["year", "leader_region"]).size().rename("fields_led").reset_index()
counts["fields_total"] = counts.groupby("year").fields_led.transform("sum")
counts.to_csv("data/patent_fields_led_by_year.csv", index=False)

# Share of all IP5 families per field, for the main countries, so the gap is visible and not only the rank.
share = d.assign(share_pct=(d.families / d.groupby(["year", "wipo_field"]).families.transform("sum") * 100).round(1))
share[share.iso3.isin(["USA", "CHN", "JPN", "DEU", "KOR"])].drop(columns="rank").to_csv(
    "data/patent_family_share_by_field_year.csv", index=False)

if __name__ == "__main__":
    print(counts.pivot(index="year", columns="leader_region", values="fields_led").fillna(0).astype(int).to_string())
