# Onboarding guide: SSVEP maps, behavioral, blue/red linear, FM100

Who this is for: a collaborator who wants to run four analysis lines in this
repo. It covers setting up, getting data in, which scripts and notebooks
matter, and what to show first. Everything else in the repo (hue,
light_meter, cappuccino_index, ssvepBeh, ssvep_beh_fm100) is optional for
these four.

## 1. Setup

### 1.1 Environment

One shared Python environment for the whole repo, managed only with `uv`
(never `pip`). Python 3.13 (`.python-version`), all dependencies pinned in
`uv.lock`.

```bash
git clone <repo> && cd DataAnalysis
uv sync                       # creates .venv from uv.lock, installs dev group (pytest)
uv run jupyter notebook       # notebooks
uv run streamlit run dashboard/Home.py   # interactive dashboard
```

Main libraries: numpy, pandas, scipy (`loadmat`), matplotlib, pingouin
(ICC, Mann-Whitney), statsmodels (MixedLM), scikit-learn, hotelling,
openpyxl, streamlit.

### 1.2 Raw data lives outside the repo

Raw data is never committed. Each loader reads from a hardcoded absolute
path under `/home/sebas/data/`. A new user must either copy the data tree to
the same layout or edit these constants (one line each):

| Modality | File | Constant | Path |
|---|---|---|---|
| SSVEP | `ssveps/scripts/update_derived.py` | `RAW_DIR` | `/home/sebas/data/ssveps` (`METxxx[b].mat`) |
| SSVEP | `ssveps/scripts/build_derived.py` | `RAW_DIR` | same |
| SSVEP | `ssveps/tests/test_ssveps.py` | `RAW_DIR` | same |
| Behavioral | `beh/scripts/loader.py` | `RAW_PATH` | `/home/sebas/data/manualTest/behavioral_table.csv` |
| Behavioral | `beh/scripts/update_table.py` | `DATA_DIR` | `/home/sebas/data/manualTest` (or pass as argument) |
| FM100 | `standardizedScores/FM100/scripts/loader.py` | `RAW_PATH` | `/home/sebas/data/standardizedScores/repeatedSessionsPY.txt` |
| Blue/red linear | `blueredLinear/notebooks/04_brtest_fm100.ipynb` (setup cell) | `DIR` | `/home/sebas/data/blueRedLinear/BRtest` (`METxxx[b].mat`) |

Some notebooks also have the path inline (`beh/01`, `ssveps/01`,
`FM100/01`, `FM100/03`, `blueredLinear/01-04`). Suggestion when sharing:
recreate `/home/sebas/data/...` or symlink it; editing 7 constants is the
alternative.

Exception: SSVEP derived CSVs (`ssveps/files/*.csv`) are committed, so SSVEP
maps work out of the box without the raw `.mat` files.

### 1.3 Conventions they need to know

- Layout per project: `<project>/scripts/` (importable modules),
  `<project>/notebooks/` (numbered, run in order), `<project>/tests/`,
  `<project>/README.md` (data dictionary + gotchas).
- Notebooks import with `sys.path.append('../scripts')`, so the Jupyter
  working directory must be the notebook's own folder (the default when
  opened from the Jupyter file browser).
- Subject ids are `METxxx`; session is a filename suffix: none = 1, `b` = 2,
  `c` = 3. Same ids across all four modalities.
- Groups: `CTR` (= HC), `CVD` (subgroup `protan`/`deutan`), `PD`, `HD`,
  `UNKNOWN`.
- **`ssveps/files/metadata.csv` is the single source of truth for
  group/subgroup.** Behavioral and FM100 loaders look group/subgroup up there
  live. New SSVEP sessions arrive as `UNKNOWN` and must be corrected by hand
  in that CSV.
- SSVEP and behavioral plots: red on x, green on y. The raw `.mat`
  `runMap` is actually `[green, red]` despite its `mapDIM` label;
  `loader.to_rows` fixes this once, pinned by tests.
- Each project has a `PLAN<project>.md` at the repo root with milestones and
  the current findings. `docs/index.md` maps the whole repo.

### 1.4 Check the setup

```bash
uv run pytest ssveps/tests beh/tests standardizedScores/FM100/tests -q
```

Tests read the real raw data, so they also confirm the paths. Some tests pin
row/subject counts and need updating when new data is added (recent
"added data" commits all touch `beh/tests/test_beh.py`).

## 2. Data ingestion: the important scripts

The order matters: **SSVEP first** (it owns group labels), then behavioral,
FM100, blue/red linear.

### 2.1 SSVEP maps (`ssveps/`)

Raw: one MATLAB `.mat` per subject-session (`runMap` 10x10 per run, usually
4 runs; `baselines` 4 trials per run; `redArray`/`greenArray` axes).

| Script | Use |
|---|---|
| `ssveps/scripts/loader.py` | `load_ssvep(path)` reads one `.mat`; `to_rows` turns it into tidy rows (fixes the axis order) |
| `ssveps/scripts/update_derived.py` | **Day-to-day ingestion.** Adds new `.mat` files to `files/metadata.csv`, `runmap.csv`, `baselines.csv`. Asks `[y/N]` before overwriting an existing session. Never touches group/subgroup |
| `ssveps/scripts/build_troughs.py` | Recomputes `subject_troughs.csv`/`group_troughs.csv` (surface fits). Rerun after every update |
| `ssveps/scripts/build_derived.py` | Full rebuild from scratch. **Wipes hand edits to `metadata.csv`.** Only for an intentional reset |

New session workflow:

```bash
# 1. drop METxxx[b].mat into the raw SSVEP folder
uv run python ssveps/scripts/update_derived.py
# 2. edit ssveps/files/metadata.csv: set group/subgroup for the new row (arrives as UNKNOWN)
uv run python ssveps/scripts/build_troughs.py
```

Derived files (`ssveps/files/`): `metadata.csv` (one row per
subject-session), `runmap.csv` (`sub_id, session, run, red_idx, green_idx,
value`), `baselines.csv`, `grid.json` (axis values), trough tables.

Analysis modules to show: `analysis.py` (`mean_grid`, normalization,
group aggregation, surface fits), `plotting.py` (all heatmaps),
`permutation.py` (cluster permutation tests), `reliability.py` (ICC maps).

Normalization: default is percent change from baseline per run
(`analysis.DEFAULT_NORMALIZE`, matches the original MATLAB). Raw values use a
sequential colormap; normalized values a diverging one centered on 0.

Minimal map example (from `ssveps/notebooks/`):

```python
import sys; sys.path.append('../scripts')
from analysis import load_runmap, load_baselines, load_metadata, DEFAULT_NORMALIZE
import plotting

runmap, base, meta = load_runmap(), load_baselines(), load_metadata()
plotting.plot_mean_run(runmap, base, "MET000", 1, normalize=DEFAULT_NORMALIZE)
plotting.plot_groups_side_by_side(runmap, base, meta, 1, [
    {"label": "HC", "group": "CTR"},
    {"label": "protan", "subgroup": "protan"},
    {"label": "deutan", "subgroup": "deutan"},
    {"label": "PD", "group": "PD"},
], normalize=DEFAULT_NORMALIZE)
```

### 2.2 Behavioral (`beh/`)

Raw: participants click the (red, green) point that looks isoluminant. Each
session arrives as a `.json`; all sessions live in one tidy CSV,
`behavioral_table.csv` (one row per click).

| Script | Use |
|---|---|
| `beh/scripts/update_table.py` | **Ingestion.** Appends new `.json` sessions to `behavioral_table.csv` (backs it up to `.bak` first) |
| `beh/scripts/loader.py` | `load_behavioral()` renames columns (`SubID`->`sub_id`, `Red`->`red`, `RunNumber`->`click`, `PartType`->`group`) and adds `subgroup` from SSVEP metadata |

New session workflow:

1. Put the `.json` in the behavioral data folder.
2. Add a row to `participant_beh_record2026.xlsx` (same folder):
   `FolderFile` (json name), `Date`, `Session`, `SUB_ID`, a 1 under exactly
   one of `CVD`/`HC`/`PD`, `added = 0`.
3. `uv run python beh/scripts/update_table.py`. Rows with `added == 0` are
   appended and flipped to `added = 1` (sheet formatting kept).

No derived files; everything is computed on load. Subjects missing from SSVEP
metadata get `subgroup = 'NA'`.

Analysis modules to show: `plotting.py` (scatter per subject/session, pooled
clouds, group grids, centroids, outlier ellipses), `comparisons.py`
(Hotelling T2, `unit='subject'` vs `'point'`), `features.py` (PCA shape
features: `orientation_deg`, `along_var`, `perp_var`), `retest.py`
(cross-session ICC).

### 2.3 FM100 (`standardizedScores/FM100/`)

Raw: one text file, one row per subject-session, with the 85 cap ids in
placement order. Reference field `MET000`/`MET000b`/`MET000c` gives the
session.

| Script | Use |
|---|---|
| `scripts/loader.py` | `load_fm100_raw()` parses the file (skips a duplicated first line, an export glitch) and adds group/subgroup from SSVEP metadata |
| `scripts/scores.py` | `build_scores(df)`: TES, PES red-green/blue-yellow, tray TES, VKS ellipse metrics. Verified against the original `templateCode/FM100.py` on every row |

New session workflow: append the new row to `repeatedSessionsPY.txt` (same
comma format as the export). No script to run; scores are computed live.
Subjects not in SSVEP metadata appear as `group='UNKNOWN'`.

Analysis modules to show: `plotting.py` (linear and radial error profiles,
per subject with one line per session, per group with +-1 SD band,
`show_cap_wheel=True` for the colored cap ring, `window=` smoothing),
`comparisons.py` (Mann-Whitney per feature, `estimate_offset`, Holm
correction, Tukey outliers).

```python
import sys; sys.path.append('../scripts')
import loader, scores, plotting
df = loader.load_fm100_raw()
s = scores.build_scores(df)
plotting.plot_subject_fm100(df, "MET038", kind="radial", window=3, show_cap_wheel=True)
plotting.plot_group_fm100(df, [{"label": "HC", "group": "CTR"},
                               {"label": "protan", "subgroup": "protan"}], kind="linear")
```

### 2.4 Blue/red linear (`blueredLinear/`)

Raw: one `.mat` per subject-session in `BRtest/` (`METxxx[b].mat`), holding a
`testData` cell array of runs: `base_NF`, `base_YF` (8 trials of red 1800 vs
blue 0) and `BR_NF_1/2`, `BR_YF_1/2` (2 non-flicker trials + blue steps).
NF = no filter, YF = yellow (blue-blocking) filter. Values are FBCCA scores
on 3 s epochs, not amplitudes. Only participants MET050-MET099.

This project has **no scripts folder**; ingestion is the load cell of
`notebooks/04_brtest_fm100.ipynb`, which globs every `MET*.mat` in `DIR`.

New session workflow:

1. Drop `METxxx[b].mat` into `BRtest/`.
2. If the session is irregular, edit the setup cell of `04`:
   `BLUE_OVERRIDE` (non-standard blue levels, e.g. MET055 s2) or
   `EXCLUDE` (a bad run, e.g. MET052 s1 YF rep 2).
3. Re-run `04` top to bottom. It regenerates `docs/figures/brlinear_*.png`.
4. Update `docs/blueRedLinearFindings.md` and `PLANblueredLinear.md`.

Blue grid: 11 steps of 170 over 0-1700 until MET055; 14 steps over 0-2210
from MET056 on. Cross-session analyses use the common first 11 steps.
`04` also loads FM100 (`sys.path.append("../../standardizedScores/FM100/scripts")`)
to compare against `PES_BY`, so FM100 must be up to date for those cells.

Notebooks `01`-`03` are early exploration on different files (pilot, 10 vs
20 Hz); `03` has a hardcoded `PARTICIPANTS` list. `04` is the one that
matters.

## 3. Core notebooks

The repo has 30+ notebooks across these four projects. These 13 are enough to
reproduce the main maps, plots and results. "Core" means start here;
"Next" means read once the core ones make sense. Everything else is
exploration, one-off checks or method walkthroughs.

| Tier | Notebook | What it shows |
|---|---|---|
| Core | `ssveps/notebooks/02_plots.ipynb` | One subject's SSVEP maps: raw vs normalized, single run, all runs, mean across runs |
| Core | `ssveps/notebooks/03_group_comparisons.ipynb` | Group-mean maps (HC, CVD, protan, deutan, PD), every normalization, interpolated view |
| Core | `beh/notebooks/01_explore.ipynb` | Click scatter plots per subject/session/group; Hotelling T2 group comparisons |
| Core | `beh/notebooks/02_shape_features.ipynb` | PCA shape features; orientation separates protan from deutan |
| Core | `standardizedScores/FM100/notebooks/01_explore.ipynb` | Loading and scoring, linear and radial error profiles, per subject and per group |
| Core | `standardizedScores/FM100/notebooks/02_group_comparisons.ipynb` | Per-feature group tests (TES, PES, VKS) |
| Core | `blueredLinear/notebooks/04_brtest_fm100.ipynb` | Full blue/red linear analysis: QC, NF vs YF curves, link to FM100 `PES_BY`, repeatability |
| Next | `ssveps/notebooks/05_permutation_testing.ipynb` | Cluster permutation tests, group vs HC |
| Next | `ssveps/notebooks/07_test_retest_reliability.ipynb` | Session 1 vs 2 ICC maps |
| Next | `ssveps/notebooks/14_hc_vs_subtypes.ipynb` | HC vs protan vs deutan maps, pairwise |
| Next | `beh/notebooks/04_reliability.ipynb` | Behavioral session-to-session reliability |
| Next | `standardizedScores/FM100/notebooks/04_hc_vs_pd.ipynb` | HC vs PD profiles and the constant-offset model |
| Next | `ssveps/notebooks/15_permutation_stability.ipynb` | Protan vs deutan cluster: does it survive 200 random seeds |

Run them in this order: SSVEP first, because the behavioral and FM100
loaders take group labels from `ssveps/files/metadata.csv`. FM100 comes
before blue/red linear, because `04_brtest_fm100` uses FM100 scores.

## 4. What to show, in order

A 30-45 minute walkthrough:

1. **Context** (5 min): `docs/experiment_summary.md` (stimulus, metamer
   idea, why these four measures) and `docs/findings.md` (results, with
   figures).
2. **Setup and ingestion** (10 min): `uv sync`, the paths table above,
   then run `update_derived.py` + edit `metadata.csv` live to show the
   group-label step. Point out that everything else reads group labels from
   that file.
3. **SSVEP maps** (10 min): `ssveps/notebooks/02_plots.ipynb` (single
   subject: raw, normalized, per run, mean) and `03_group_comparisons.ipynb`
   (groups side by side, all normalizations, 100x100 interpolated view).
   Optional depth: `05_permutation_testing`, `07_test_retest_reliability`,
   `14_hc_vs_subtypes`.
4. **Behavioral** (5 min): `beh/notebooks/01_explore.ipynb` (scatter plots,
   Hotelling T2) and `02_shape_features.ipynb`, the strongest result:
   PCA line orientation separates protan from deutan (p = 0.0003).
5. **FM100** (5 min): `standardizedScores/FM100/notebooks/01_explore.ipynb`
   (scoring, radial/linear plots) and `02_group_comparisons.ipynb`.
6. **Blue/red linear** (5 min): `blueredLinear/notebooks/04_brtest_fm100.ipynb`
   with `docs/blueRedLinearFindings.md` next to it. Still a pilot (n = 9,
   all CTR); results are leads, nothing significant.
7. **Dashboard** (2 min): `uv run streamlit run dashboard/Home.py`. FM100,
   Behavioral and SSVEP pages with group selectors; no blue/red page yet.

## 5. Gotchas worth saying out loud

- Do not run `ssveps/scripts/build_derived.py` casually; it resets
  `metadata.csv` and loses the hand-corrected group labels.
- `beh/scripts`, `ssveps/scripts` and `FM100/scripts` each have their own
  `loader.py`/`plotting.py`. Fine in notebooks (one kernel per notebook);
  in a single long-running process (Streamlit, a combined script) use
  `dashboard/_pagesetup.py`'s `use_scripts` or clear `sys.modules`.
- SSVEP subjects MET037-040 have 3 runs, not 4. The code handles it.
- Behavioral `green` can exceed 2000 (the SSVEP range); plots keep the SSVEP
  axis limits for comparability, not as a clip.
- Statistics are run at the subject level (one value per subject) by
  default, to avoid pseudoreplication. Sessions are aggregated one at a time
  so two-session subjects are not double-counted.
- `templateCode/` folders hold the original MATLAB/Python the Python code
  was ported from and checked against. `ssveps/templateCode` is not tracked
  in git.

## 6. Where to read more

| Question | Document |
|---|---|
| Map of the whole repo | `docs/index.md` |
| Results narrative | `docs/findings.md` |
| Experimental context | `docs/experiment_summary.md` |
| SSVEP methods (normalization, ICC, permutation) | `docs/methods.md` |
| Function signatures | `docs/api_reference.md` (SSVEP), `docs/beh_api_reference.md`, `docs/fm100_api_reference.md` |
| Blue/red linear results | `docs/blueRedLinearFindings.md` |
| Field definitions and quirks | each project's `README.md` |
| Current milestones | `PLANssveps.md`, `PLANbeh.md`, `PLANScores.md`, `PLANblueredLinear.md` |
