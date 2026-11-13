"""Regenerate the 80 nanotube diameters of Fig. 3c in PMC12462456 from np.random.seed(42).

Paper: "Symmetry-broken MoS2 nanotubes through sequential sulfurization of MoO2 nanowires",
Nature Communications 2025. https://doi.org/10.1038/s41467-025-63333-1

The Source Data workbook (41467_2025_63333_MOESM4_ESM.xlsx, sheet "Fig.3c", transcribed in
PMC12462456-nanotube-diameters.csv) has a "Counts" table (8 diameter bins, 20-90 nm, 80 nanotubes in
all) and, in columns "20 nm" ... "90 nm", one diameter per nanotube. Recipe:

    np.random.seed(42)
    for each bin in column order:   # 20 nm, 30 nm, ... 90 nm
        values = np.random.uniform(centre - 5, centre + 5, Counts)   # printed to 1 decimal

Every draw is consecutive: stream positions 0-79, bins in column order.

Run:  python replay.py   (needs only numpy; writes compare.csv; exits non-zero if any claimed
cell fails to reproduce). Two cells of the 90 nm column are known not to reproduce; they are
listed in NOT_REPRODUCED, written to compare.csv, and discussed in the README.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NAME = "PMC12462456-nanotube-diameters.csv"

# cells known not to reproduce (sheet row, column): see README, "Not explained"
NOT_REPRODUCED = {(5, "90 nm"), (6, "90 nm")}

rows = list(csv.DictReader(open(HERE / NAME, encoding="utf-8")))
bins = [(int(r["Diameter (nm)"]), int(r["Counts"])) for r in rows if r["Counts"]]   # (centre, count)
assert sum(n for _, n in bins) == 80

np.random.seed(42)
out, tally = [], {}
pos = 0
for centre, n in bins:
    col = f"{centre} nm"
    draws = np.random.uniform(centre - 5, centre + 5, n)       # exact generator output
    cells = [(int(r["sheet_row"]), r[col]) for r in rows if r[col] != ""]
    assert len(cells) == n, f"{col}: {len(cells)} published values but Counts = {n}"
    for k, ((sheet_row, text), g) in enumerate(zip(cells, draws)):
        pub = float(text)
        known = (sheet_row, col) in NOT_REPRODUCED
        ok = round(pub * 10) == round(g * 10)                   # same value printed to 1 decimal
        d = pub - g
        t = tally.setdefault(col, [0, 0, 0])                    # reproduced, claimed, listed as not reproduced
        if known:
            t[2] += 1
        else:
            t[1] += 1
            t[0] += ok
        out.append({"column": col, "sheet_cell": f"{'FGHIJKLM'[(centre - 20) // 10]}{sheet_row}",
                    "stream_position": pos + k, "published": text, "generated": repr(float(g)),
                    "diff": "0" if d == 0 else f"{d:.2e}", "listed_as_not_reproduced": "yes" if known else ""})
    pos += n

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

ok = n = 0
for col, (k_ok, k_n, k_known) in tally.items():
    print(f"{col}: {k_ok} of {k_n} claimed values reproduced" + (f" ({k_known} more listed as not reproduced)" if k_known else ""))
    ok += k_ok
    n += k_n
print(f"\n{ok} of {n} claimed values reproduced ({len(NOT_REPRODUCED)} further cells not reproduced, see README).")
sys.exit(0 if ok == n else 1)
