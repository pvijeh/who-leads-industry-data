"""Share of world manufacturing, 1750-2024, from two sources that do not overlap:
Bairoch (1982) for 1750-1980 (volume of output, handicrafts included) and the World Bank
for 1997 onward (value added in current US dollars). The two are not the same measure."""
import json
import pandas as pd

b = pd.read_csv("data/bairoch_1982_manufacturing_shares.csv")
cols = {"united_kingdom": "United Kingdom", "germany": "Germany", "united_states": "United States",
        "japan": "Japan", "china": "China"}
rows = [{"year": r["year"], "country": name, "share_pct": r[c], "source": "Bairoch 1982"}
        for r in b.to_dict("records") for c, name in cols.items()]
j = json.load(open("raw/worldbank_manufacturing_value_added.json"))[1]
w = pd.DataFrame([{"iso": x["countryiso3code"], "year": int(x["date"]), "v": x["value"]} for x in j]).dropna()
w = w.pivot(index="year", columns="iso", values="v")
iso = {"GBR": "United Kingdom", "DEU": "Germany", "USA": "United States", "JPN": "Japan", "CHN": "China",
       "EUU": "European Union"}
for code, name in iso.items():
    s = (w[code] / w["WLD"] * 100).dropna().round(1).loc[:2024]  # 2025 is incomplete
    rows += [{"year": y, "country": name, "share_pct": v, "source": "World Bank NV.IND.MANF.CD"} for y, v in s.items()]
out = pd.DataFrame(rows).sort_values(["country", "year"])
out.to_csv("data/manufacturing_share_1750_2024.csv", index=False)
p = out[out.source.str.startswith("World")].pivot(index="year", columns="country", values="share_pct")
print(p.loc[2004:2012].to_string()); print(p.tail(4).to_string())
