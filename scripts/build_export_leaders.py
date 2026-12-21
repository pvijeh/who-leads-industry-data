"""Count, for every year 1962-2024, how many traded products each country is the world's
largest exporter of. Input: Harvard Growth Lab Atlas of Economic Complexity, SITC rev. 2
4-digit country-product-year file (CC0). Run scripts/fetch_atlas.sh first."""
import pandas as pd

RAW = "raw/"
EUROPE = set("""AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT NLD
POL PRT ROU SVK SVN ESP SWE GBR CHE NOR ISL""".split())
NOT_COUNTRIES = {"ANS"}  # "areas not specified"


def region(iso):
    if iso == "USA": return "United States"
    if iso == "CHN": return "China"
    if iso == "JPN": return "Japan"
    if iso in EUROPE: return "Europe"
    return "Rest of world"


def main():
    d = pd.read_csv(RAW + "sitc_country_product_year_4.csv", dtype={"product_sitc_code": str},
                    usecols=["country_iso3_code", "product_sitc_code", "year", "export_value"])
    d = d[(d.export_value > 0) & ~d.country_iso3_code.isin(NOT_COUNTRIES)]
    names = pd.read_csv(RAW + "product_sitc.csv", dtype=str)
    names = names[names.product_level == "4"].set_index("product_sitc_code").product_name
    countries = pd.read_csv(RAW + "location_country.csv").set_index("country_iso3_code").country_name_short

    d = d.sort_values(["year", "product_sitc_code", "export_value"], ascending=[True, True, False])
    d["rank"] = d.groupby(["year", "product_sitc_code"]).cumcount() + 1
    world = d.groupby(["year", "product_sitc_code"]).export_value.sum().rename("world_exports_usd")
    top = d[d["rank"] == 1].set_index(["year", "product_sitc_code"])
    second = d[d["rank"] == 2].set_index(["year", "product_sitc_code"])
    out = pd.DataFrame({
        "leader_iso3": top.country_iso3_code,
        "leader_exports_usd": top.export_value,
        "runner_up_iso3": second.country_iso3_code,
        "runner_up_exports_usd": second.export_value,
    }).join(world).reset_index()
    out["leader"] = out.leader_iso3.map(countries)
    out["leader_region"] = out.leader_iso3.map(region)
    out["leader_share"] = (out.leader_exports_usd / out.world_exports_usd).round(4)
    out["product_name"] = out.product_sitc_code.map(names)
    out["sitc_section"] = out.product_sitc_code.str[0]
    # Manufactured goods: SITC sections 5-8 minus division 68 (non-ferrous metals), the usual UN definition.
    out["manufactured"] = out.sitc_section.isin(list("5678")) & (out.product_sitc_code.str[:2] != "68")
    # Product Complexity Index from the Atlas: how hard a product is to make, judged by which countries export it.
    pci = pd.read_csv(RAW + "sitc_product_year_4.csv", dtype={"product_sitc_code": str})[["product_sitc_code", "year", "pci"]]
    out = out.merge(pci, on=["product_sitc_code", "year"], how="left")
    labels = ["1 simplest", "2", "3", "4 most complex"]
    out["complexity_quartile"] = None
    m = out.manufactured
    out.loc[m, "complexity_quartile"] = out[m].groupby("year").pci.transform(
        lambda s: pd.qcut(s, 4, labels=labels).astype(str))
    cols = ["year", "product_sitc_code", "product_name", "manufactured", "pci", "complexity_quartile", "leader_iso3", "leader", "leader_region",
            "leader_share", "leader_exports_usd", "runner_up_iso3", "runner_up_exports_usd", "world_exports_usd"]
    out[cols].to_csv("data/top_exporter_by_product_year.csv", index=False)

    rows = []
    for scope, sub in (("manufactured goods", out[out.manufactured]), ("all goods", out)):
        n = sub.groupby("year").size()
        for key, label in (("leader_region", "region"), ("leader", "country")):
            c = sub.groupby(["year", key]).size().rename("products_led").reset_index()
            c.columns = ["year", "name", "products_led"]
            c["level"] = label
            c["scope"] = scope
            c["products_total"] = c.year.map(n)
            rows.append(c)
    counts = pd.concat(rows)
    counts["share_of_products"] = (counts.products_led / counts.products_total).round(4)
    counts = counts[["scope", "level", "year", "name", "products_led", "products_total", "share_of_products"]]
    counts.sort_values(["scope", "level", "year", "products_led"], ascending=[True, True, True, False]).to_csv(
        "data/products_led_by_year.csv", index=False)

    q = out[out.manufactured].groupby(["year", "complexity_quartile", "leader_region"]).size().rename("products_led").reset_index()
    q["products_total"] = q.groupby(["year", "complexity_quartile"]).products_led.transform("sum")
    q.to_csv("data/products_led_by_complexity.csv", index=False)

    m = counts[(counts.scope == "manufactured goods") & (counts.level == "region")]
    print(m.pivot(index="year", columns="name", values="products_led").fillna(0).astype(int).iloc[::4].to_string())
    m = counts[(counts.scope == "manufactured goods") & (counts.level == "country")]
    for y in (1962, 1980, 2000, 2024):
        print(y, m[m.year == y].nlargest(8, "products_led")[["name", "products_led"]].values.tolist())


if __name__ == "__main__":
    main()
