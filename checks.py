"""Consistency checks on Fig. 3c of PMC12462456 that need no random-number generator.

Run:  python checks.py   (numpy only)
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "PMC12462456-nanotube-diameters.csv", encoding="utf-8")))
bins = [(int(r["Diameter (nm)"]), int(r["Counts"])) for r in rows if r["Counts"]]
vals = {c: [float(r[f"{c} nm"]) for r in rows if r[f"{c} nm"] != ""] for c, _ in bins}
allv = np.array([v for c, _ in bins for v in vals[c]])
centres = np.repeat([c for c, _ in bins], [n for _, n in bins])

print("1. Counts table vs the per-nanotube columns")
print("   Counts column:           ", [n for _, n in bins], "sum", sum(n for _, n in bins))
print("   values per column:       ", [len(vals[c]) for c, _ in bins], "sum", len(allv))
print("   Fig. 3c caption says n = 80: sum of the Counts =", sum(n for _, n in bins))

print("2. Every column holds values inside its own +-5 nm window")
inside = np.abs(allv - centres) <= 5
print(f"   {int(inside.sum())} of {len(allv)} values lie within label +- 5 nm "
      f"(min offset {np.min(allv - centres):+.1f}, max {np.max(allv - centres):+.1f})")

print("3. Summary statistics: caption of Fig. 3c vs the values in the sheet")
print(f"   caption: mean 54.5 +- 15.4 nm, median 51.8 nm, n = 80; text: average diameter of about 51 nm")
print(f"   sheet:   mean {allv.mean():.2f}, SD {allv.std(ddof=1):.2f} (population SD {allv.std():.2f}), "
      f"median {np.median(allv):.2f}, n = {len(allv)}")
print(f"   the Counts table alone (each nanotube at its bin label): mean {centres.mean():.3f}, "
      f"population SD {centres.std():.2f} (sample SD {centres.std(ddof=1):.2f}), median {np.median(centres):.1f}")

print("4. Rounding pattern")
whole = [float(r[f"{c} nm"]) for r in rows for c, _ in bins if r[f"{c} nm"] != ""]
n_whole = sum(1 for v in whole if abs(v - round(v)) < 1e-9)
print(f"   all values have at most 1 decimal; {n_whole} of {len(whole)} are whole numbers "
      f"(10% expected if the last digit is uniform: {len(whole) / 10:.0f})")
tenth = np.round(allv * 10).astype(int) % 10
print("   last-digit counts 0-9:", np.bincount(tenth, minlength=10).tolist())

print("5. The two 90 nm cells that do not reproduce (see README, Not explained)")
g = np.random.RandomState(42).random_sample(80)
gen = centres - 5 + 10 * g
pub90 = np.array(vals[90])
gen90 = gen[-5:]
for i in (0, 1):
    print(f"   M{5 + i}: published {pub90[i]}, generated {gen90[i]:.4f}, difference {pub90[i] - gen90[i]:+.4f}")
print(f"   sum of the two: published {pub90[0] + pub90[1]:.1f}, generated {gen90[0] + gen90[1]:.4f}")
print(f"   90 nm column mean: published {pub90.mean():.3f}, generated {gen90.mean():.3f}; "
      f"the other 3 cells match to {np.max(np.abs(pub90[2:] - gen90[2:])):.3f}")
print("   all-80 mean/SD/median with the 2 cells replaced by the generated values: "
      f"{(np.r_[allv[:-5], gen90]).mean():.2f} / {(np.r_[allv[:-5], gen90]).std(ddof=1):.2f} / "
      f"{np.median(np.r_[allv[:-5], gen90]):.2f}")
