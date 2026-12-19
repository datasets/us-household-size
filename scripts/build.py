"""Build data/us-household-size.csv from Census Bureau tables HH-6 and HH-4 (archive/hh6.xls, archive/hh4.xls).
    pip install xlrd && python3 scripts/build.py

One row per year (1940, then 1947 onwards): households and the average number of people per household and per
family (HH-6), and from 1960 the number of households with one to seven or more people (HH-4). Where the tables give a
year twice (an original and a revised estimate, marked r), the revised row is kept. Stops if the headers change, a
year repeats unexpectedly, the two tables disagree on the household total, or the sizes do not add up to the total.
"""
import csv, pathlib, re
import xlrd

ROOT = pathlib.Path(__file__).resolve().parent.parent
SIZES = ["one", "two", "three", "four", "five", "six", "seven_plus"]
FIELDS = (["year", "households_thousands", "people_per_household", "under_18_per_household", "adults_per_household",
           "family_households_thousands", "people_per_family"]
          + [f"{s}_person_households_thousands" for s in SIZES] + ["one_person_share_pct", "note"])
NOTES = {"r": "revised (later census population controls)", "s": "2014 CPS ASEC questionnaire redesign",
         "t": "population estimates method changed; change from the previous year mixes real change and method"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


def rows(name, header_row, header_cells):
    s = xlrd.open_workbook(ROOT / "archive" / f"{name}.xls").sheet_by_index(0)
    got = [str(c).strip() for c in s.row_values(header_row)[:len(header_cells)]]
    if got != header_cells:
        fail(f"{name} header changed: {got}")
    out = {}
    for i in range(header_row + 1, s.nrows):
        v = s.row_values(i)
        m = re.fullmatch(r"(\d{4})(?:\.0)?( Census)?([rst]?)", str(v[0]).strip())
        if not m:
            continue
        year, flag = int(m.group(1)), m.group(3)
        if year in out and not (flag == "r" or out[year][0] == "r"):
            fail(f"{name}: {year} repeats without a revised mark")
        if year in out and out[year][0] == "r":
            continue  # the revised row came first (tables run newest first); drop the original
        out[year] = (flag, v)
    return out


h6 = rows("hh6", 8, ["", "Total", "Average population per household"])
h4 = rows("hh4", 8, ["", "", "One", "Two", "Three", "Four", "Five", "Six", "Seven or more"])
out = []
for year in sorted(h6):
    flag, v = h6[year]
    na = lambda x: "" if x == "N" else round(x, 2)  # N: not available
    r = {"year": year, "households_thousands": int(v[1]), "people_per_household": round(v[2], 2), "under_18_per_household": na(v[3]),
         "adults_per_household": na(v[4]), "family_households_thousands": int(v[6]), "people_per_family": round(v[7], 2)}
    for k in SIZES:
        r[f"{k}_person_households_thousands"] = ""
    r["one_person_share_pct"] = ""
    if year in h4:
        flag4, w = h4[year]
        if flag4 != flag or int(w[1]) != r["households_thousands"]:
            fail(f"{year}: HH-4 total {w[1]}{flag4} vs HH-6 {v[1]}{flag}")
        sizes = [int(x) for x in w[2:9]]
        if abs(sum(sizes) - int(w[1])) > max(30, int(w[1]) // 1000):  # details may not sum to the total (rounding; 4 significant digits from 2026)
            fail(f"{year}: sizes sum to {sum(sizes)}, total {w[1]}")
        for k, x in zip(SIZES, sizes):
            r[f"{k}_person_households_thousands"] = x
        r["one_person_share_pct"] = f"{100 * sizes[0] / int(w[1]):.1f}"
    elif year >= 1960:
        fail(f"{year}: in HH-6 but not HH-4")
    r["note"] = NOTES.get(flag, "")
    out.append(r)
if set(h4) - set(h6):
    fail(f"years in HH-4 only: {sorted(set(h4) - set(h6))}")
with open(ROOT / "data" / "us-household-size.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/us-household-size.csv: {len(out)} years, {out[0]['year']} to {out[-1]['year']}")
