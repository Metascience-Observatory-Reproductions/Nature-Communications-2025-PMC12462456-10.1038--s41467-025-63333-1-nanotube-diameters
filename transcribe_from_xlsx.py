"""Rebuild PMC12462456-nanotube-diameters.csv from the supplementary workbook.

Needs openpyxl and the workbook in sources/ (41467_2025_63333_MOESM4_ESM.xlsx, from the PMC
Open Access bucket / the journal's Source Data file). Not needed to run replay.py or checks.py.
"""
import csv
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
ws = openpyxl.load_workbook(HERE / "sources" / "41467_2025_63333_MOESM4_ESM.xlsx")["Fig.3c"]
header = ["sheet_row"] + [ws.cell(3, c).value for c in (3, 4)] + [ws.cell(3, c).value for c in range(6, 14)]
with open(HERE / "PMC12462456-nanotube-diameters.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(header)
    for r in range(4, 29):
        vals = [ws.cell(r, c).value for c in [3, 4] + list(range(6, 14))]
        w.writerow([r] + ["" if v is None else v for v in vals])
