# Reproducing data in "Symmetry-broken MoS2 nanotubes through sequential sulfurization of MoO2 nanowires" with a random number generator

**Summary**
- The Source Data sheet **Fig.3c** lists 80 nanotube diameters in eight columns ("20 nm" to "90 nm"), plus a "Counts" table with one count per column. **78 of the 80 diameters** are reproduced at their printed precision by NumPy's legacy generator with seed 42.
- The recipe is one pass through the stream: each column takes as many draws as its count and maps them to a 10 nm window around its label, `uniform(label - 5, label + 5, count)`, printed to one decimal. The eight columns are consecutive stream positions 0-79.
- The paper presents the figure as "Violin plot of nanotube diameters (n = 80)" with "Source data are provided as a Source Data file". It does not say the diameters were simulated.
- Two cells of the "90 nm" column (M5, M6) are about 1.01 nm away from the generated values and are not reproduced. The mean, SD and median in the figure caption also differ from the sheet's.

## Paper

Lei Luo, Yao Wu, Lei Li, et al., Zheng Liu. "Symmetry-broken MoS2 nanotubes through sequential
sulfurization of MoO2 nanowires." *Nature Communications* 2025; 16: 8394, published 25 September 2025.
[doi:10.1038/s41467-025-63333-1](https://doi.org/10.1038/s41467-025-63333-1) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12462456).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

Sheet **Fig.3c** of the Source Data workbook (`41467_2025_63333_MOESM4_ESM.xlsx`, the sheet is headed
"Fig.3c Diameter distribution") has two blocks:
- a table of 8 diameter bins (20, 30, ... 90 nm) with a "Counts" column: 1, 5, 16, 24, 17, 9, 3, 5, which sum to 80;
- eight columns "20 nm" to "90 nm" listing that many diameters each, to one decimal (for example 18.7 under "20 nm", 47.9 to 51.6 under "50 nm").

`PMC12462456-nanotube-diameters.csv` is the sheet's rows 4-28, transcribed with the sheet's own column names.

What the paper says about the values (Results, "Characterizations of MoS2 nanotubes"):
- The Figure 3 caption: "Violin plot of nanotube diameters (n = 80), with mean (54.5 ± 15.4 nm) and median (51.8 nm) indicated." It ends "Source data are provided as a Source Data file."
- The text: "the structures exhibit a high aspect ratio exceeding 1000 and an average diameter of ≈51 nm."
- Data availability: "The data that support the findings of this study are available from the corresponding authors upon request. Source data are provided with this paper."

The sheet carries no notes, and the Methods do not say how the diameters were measured or that they were simulated. The only simulations the paper describes are gas-flow modelling and DFT calculations ("Simulation methods"), which do not relate to this sheet.

## Finding

The 80 diameters follow this recipe:

```python
import numpy as np

np.random.seed(42)
for centre, n in [(20, 1), (30, 5), (40, 16), (50, 24), (60, 17), (70, 9), (80, 3), (90, 5)]:
    diameters = np.round(np.random.uniform(centre - 5, centre + 5, n), 1)   # one column of Fig.3c
```

- **Ranges.** Each column is uniform on the 10 nm window centred on its label: "50 nm" on [45, 55), and so on. All 80 published values lie inside their own window (`checks.py`, 2).
- **Stream positions.** The eight columns use stream positions 0-79 in column order, with no gap. The number of draws per column is the sheet's "Counts" value.
- **Reproduced.** 78 of 80 cells, every cell of columns "20 nm" to "80 nm" and 3 of 5 in "90 nm". Whole numbers such as 47 are 47.0 printed without the decimal.
- **Not reproduced.** "90 nm" cells M5 and M6 (see *Not explained*).
- **Derived columns.** The "Counts" table equals the number of values per column by construction; no other derived column exists in the sheet.
- The paper does not say the diameters were simulated.
- The same recipe runs in MATLAB or GNU Octave (`replay.m`).

Run `python replay.py` (NumPy only). It writes `compare.csv` and exits non-zero if any claimed cell fails:

    78 of 78 claimed values reproduced (2 further cells not reproduced, see README).

`octave --no-gui --quiet replay.m` prints `78 of 78 claimed values reproduced in MATLAB/Octave (2 further cells not reproduced, see README).`

## Published vs generated values

First and last value of each column, generated rounded as printed (`compare.csv` has all 80 rows, with the exact generated values).

<table>
<tr><th rowspan="2">Bin (column)</th><th rowspan="2">Draws</th><th colspan="3">First value</th><th colspan="3">Last value</th></tr>
<tr><th>Cell</th><th>Published</th><th>Generated</th><th>Cell</th><th>Published</th><th>Generated</th></tr>
<tr><td>20 nm</td><td>0</td><td>F5</td><td>18.7</td><td>18.7</td><td>F5</td><td>18.7</td><td>18.7</td></tr>
<tr><td>30 nm</td><td>1-5</td><td>G5</td><td>34.5</td><td>34.5</td><td>G9</td><td>26.6</td><td>26.6</td></tr>
<tr><td>40 nm</td><td>6-21</td><td>H5</td><td>35.6</td><td>35.6</td><td>H20</td><td>36.4</td><td>36.4</td></tr>
<tr><td>50 nm</td><td>22-45</td><td>I5</td><td>47.9</td><td>47.9</td><td>I28</td><td>51.6</td><td>51.6</td></tr>
<tr><td>60 nm</td><td>46-62</td><td>J5</td><td>58.1</td><td>58.1</td><td>J21</td><td>63.3</td><td>63.3</td></tr>
<tr><td>70 nm</td><td>63-71</td><td>K5</td><td>68.6</td><td>68.6</td><td>K13</td><td>67</td><td>67.0</td></tr>
<tr><td>80 nm</td><td>72-74</td><td>L5</td><td>75.1</td><td>75.1</td><td>L7</td><td>82.1</td><td>82.1</td></tr>
<tr><td>90 nm</td><td>75-79</td><td>M5</td><td>93.3</td><td>92.3 (not reproduced)</td><td>M9</td><td>86.2</td><td>86.2</td></tr>
</table>

The largest difference over the 78 reproduced cells is 0.05 nm, half the printed step. The two cells that do not reproduce, with the three that do:

<table><tr><th>90 nm cell</th><th>Draw</th><th>Published</th><th>Generated</th><th>Diff</th></tr>
<tr><td>M5</td><td>75</td><td>93.3</td><td>92.2901</td><td>1.01e+00</td></tr>
<tr><td>M6</td><td>76</td><td>91.7</td><td>92.7127</td><td>-1.01e+00</td></tr>
<tr><td>M7</td><td>77</td><td>85.7</td><td>85.7404</td><td>-4.04e-02</td></tr>
<tr><td>M8</td><td>78</td><td>88.6</td><td>88.5847</td><td>1.53e-02</td></tr>
<tr><td>M9</td><td>79</td><td>86.2</td><td>86.1587</td><td>4.13e-02</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The Counts table matches the columns.** Counts 1, 5, 16, 24, 17, 9, 3, 5 equal the number of values in each column, and sum to 80, the caption's n.
2. **Every value sits inside its own bin window.** 80 of 80 values lie within the label +- 5 nm (offsets from -4.9 to +4.9).
3. **The caption's summary statistics do not match the sheet.**
   - Caption: mean 54.5 ± 15.4 nm, median 51.8 nm. Text: "average diameter of ≈51 nm".
   - Sheet: mean 54.04, SD 15.83 (sample) or 15.73 (population), median 51.70, n = 80.
   - The Counts table alone (each nanotube at its bin label) has mean 54.375, population SD 15.40, median 50.0. The SD equals the caption's 15.4 but the mean and median do not.
4. **Rounding.** All values have at most one decimal; 11 of 80 are whole numbers (about 8 expected if the last digit is uniform).
5. **The two cells that do not reproduce sum to the generated sum.** Published M5 + M6 = 185.0; generated 185.0028. The published 90 nm mean is 89.100, the generated 89.097. Replacing the two cells with the generated values leaves the sheet's mean, SD and median unchanged at 54.04 / 15.83 / 51.70.
6. **A detector run agrees** (`screen/out/`). `rngdetect screen` on the 80 offsets (`screen/fig3c_offset_in_bin_all80.csv`) finds seed 42 at stream offset 0 for 75 consecutive values (the first 75, up to the 90 nm column), log10 chance -115.8. The same run on Fig.S12 (`screen/figS12_walls_inner_diameter.csv`, 50 rows) finds nothing.

## Not explained

- **"90 nm" cells M5 (93.3) and M6 (91.7).** The generated values are 92.29 and 92.71, so the published values are +1.01 and -1.01 away. Their sum is unchanged to 0.003 and the three other 90 nm cells reproduce. Possible explanations, none checked: a later manual edit of two entries, or a different version of the data.
- **The caption's mean 54.5, median 51.8 and the text's "≈51 nm".** None equals the sheet's statistics (54.04, 51.70). Only the SD of the Counts-table alone (15.40) matches a caption number. The figure's data source is not established.
- **Other sheets.** Fig.S12 was screened (`screen/out`) with no hit. The original screen of the whole workbook (the screen's run record) reported only the three columns "40 nm", "50 nm" and "60 nm" of this sheet; the other five columns were found here by continuing the same stream.
- **Where the values came from.** The sheet is given as the source of the Fig. 3c violin plot, but how the diameters were obtained is not stated.

## Open checks

- Compare the published Fig. 3c violin plot with the 80 values (shape, mean and median markers). The figure was not examined.
- Look for an earlier version of the data (preprint, thesis, earlier Source Data) to compare the "90 nm" cells with; one web search found none.
- The Source Data cites no raw images or measurement files.

## Technical notes

- `np.random.seed(42)` seeds NumPy's legacy Mersenne Twister; `uniform(low, high, n)` is `low + (high - low) * random_sample(n)`, each double built from two 32-bit outputs.
- MATLAB's `rng(42)` stream is the same Mersenne Twister; `replay.m` loads `mt19937_seed42_state.txt` in Octave.
- The screen's three blocks (columns 40, 50, 60 nm at stream positions 6-21, 22-45, 46-62) are consecutive parts of this one stream, with 0-5 and 63-79 belonging to the other columns.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2025_63333_MOESM4_ESM.xlsx [Fig.3c], column '50 nm' | `np.random.seed(42)`, then `45 + 10 * np.random.random_sample(46)` | `rng(42)`, then `45 + 10 * rand(46, 1)` | 22–45 | 24 of 24 |
| F1B2 | 41467_2025_63333_MOESM4_ESM.xlsx [Fig.3c], column '60 nm' | `np.random.seed(42)`, then `55 + 10 * np.random.random_sample(63)` | `rng(42)`, then `55 + 10 * rand(63, 1)` | 46–62 | 17 of 17 |
| F1B3 | 41467_2025_63333_MOESM4_ESM.xlsx [Fig.3c], column '40 nm' | `np.random.seed(42)`, then `35 + 10 * np.random.random_sample(22)` | `rng(42)`, then `35 + 10 * rand(22, 1)` | 6–21 | 16 of 16 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PMC12462456-nanotube-diameters.csv` | sheet Fig.3c, rows 4-28, as published |
| `replay.py` | regenerates the 80 diameters with NumPy and compares them; writes `compare.csv` |
| `replay.m`, `mt19937_seed42_state.txt` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published, generated and diff for each of the 80 diameters |
| `transcribe_from_xlsx.py` | rebuilds the CSV from the workbook in `sources/` (needs openpyxl) |
| `screen/` | `rngdetect screen` inputs and output for the checks above |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "The authors gratefully acknowledge financial support from the National Natural Science Foundation of China (62288102, 62371397, 62304182, and 62471396), the Fundamental Research Funds for the Central Universities, and the Open Test Funding Project from the Analytical & Testing Center of Northwestern Polytechnical University (2023T008). Y.W. acknowledges the Facility for analysis, characterization, testing, and simulation (FACTS), Nanyang Technological University, Singapore, for the use of their electron microscopy facilities. Z.L. acknowledges the support from the National Research Foundation, Singapore, under its Competitive Research Programme (CRP) (NRF-CRP22-2019-0007). This research is supported by A*STAR under its AME IRG Grant (Project No. A2083c0052), supported from the Singapore Ministry of Education under its Academic Research Fund Tier 2 (T2EP50223-0008) and Tier 3 Programme “Geometrical Quantum Materials” (MOE2018-T3-1-002), and its Research Centre of Excellence award to the Institute for Functional Intelligent Materials (Project No. EDUNC-33-18-279-V12)."
