# Blue/red linear collaborator notebook (05) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Start `blueredLinear/notebooks/05_brtest_11DEC26.ipynb` (config, documented session fixes, loading, a load check) backed by a small raw-data loader `blueredLinear/scripts/brtest.py`; normalization and plots are added afterwards, cell by cell, with Sebastian.

**Architecture:** `brtest.py` turns a folder of `METxxx[b|c][L].mat` files into one tidy table of raw trial scores, nothing more. The notebook holds paths, fixes, FM100 matching and (later) normalization, analysis and plots. FM100 scores come from `standardizedScores/FM100/scripts` (`loader.load_fm100_raw(path)`, `scores.build_scores(df)`).

**Tech Stack:** Python 3.13, numpy, pandas, scipy.io.loadmat, matplotlib, pytest; `uv` only.

**Spec:** `docs/superpowers/specs/2026-12-11-brtest-05-notebook-design.md`

## Global Constraints

- `uv` only (`uv run ...`); never pip.
- Keep it simple; no extra features, no defensive code beyond the checks listed here. No emojis.
- Do not commit: Sebastian commits himself. Leave changes in the working tree.
- On this PC: `BR_DIR = /home/sebas/data/blueRedLinear/BRtest`, `FM100_FILE = /home/sebas/data/standardizedScores/repeatedSessionsPY.txt`.
- Session fixes, values as in `04`: `BLUE_OVERRIDE = {("MET055", 2): np.linspace(0, 1700, 14)}`, `EXCLUDE = {("MET052", 1, "YF", 2)}`.
- Blue grid: step 170 DAC; standard blue for step i is `i * 170`.
- Session from name: no suffix = 1, `b` = 2, `c` = 3; a trailing `L` is ignored.
- No group columns in the notebook's tables.

## Review Focus

1. `.mat` names with the `L` suffix (`MET000L.mat`, `MET059bL.mat`): parsed to the same pid/session as without it.
2. Both `MET059b.mat` and `MET059bL.mat` in the folder: must raise (duplicate session), not double the data.
3. Wrong `BR_DIR` (no `MET*.mat` found): must raise with the folder in the message, not return an empty table.
4. A `MET*.mat` whose name does not match the pattern (e.g. `MET059_old.mat`): must raise naming the file.
5. A blue/red session with no FM100 row: listed by the notebook, kept in the table (FM100 columns NaN).

---

### Task 1: Helper module `brtest.py`

**Files:**
- Create: `blueredLinear/scripts/brtest.py`
- Test: `blueredLinear/tests/test_brtest.py`

**Interfaces:**
- Produces:
  - `parse_name(stem: str) -> tuple[str, int]`: `"MET059b" -> ("MET059", 2)`, `"MET000L" -> ("MET000", 1)`. Regex `^(MET\d{3})([bc]?)L?$`; raises `ValueError` naming the stem otherwise.
  - `load_trials(br_dir, blue_override: dict | None = None, exclude: set | None = None) -> pd.DataFrame`, columns `pid, session, filt ("NF"/"YF"), kind ("base"/"lead"/"br"), rep (0 for base, 1/2 otherwise), trial (1-based within base, else NaN), blue (DAC, br rows only, else NaN), raw`. Reads `testData` (`loadmat(f, squeeze_me=True, struct_as_record=False)`), runs `base_{filt}` (`runData`, 8 trials) and `BR_{filt}_{rep}` (`baselines` -> lead rows, `runData` -> br rows with blue `blue_override.get((pid, session), arange(n) * 170)`). Skips `(pid, session, filt, rep)` in `exclude`. Raises `FileNotFoundError` if no `MET*.mat`, `ValueError` on a duplicate `(pid, session)`.

- [ ] **Step 1: Write the failing tests** (real data at `/home/sebas/data/blueRedLinear/BRtest`, same practice as the other project tests)

```python
def test_parse_name_handles_session_and_L_suffix():
    assert parse_name("MET059") == ("MET059", 1)
    assert parse_name("MET059b") == ("MET059", 2)
    assert parse_name("MET059c") == ("MET059", 3)
    assert parse_name("MET000L") == ("MET000", 1)
    assert parse_name("MET059bL") == ("MET059", 2)
    with pytest.raises(ValueError, match="MET059_old"):
        parse_name("MET059_old")

def test_load_trials_real_data(trials):  # fixture: load_trials(BR_DIR, BLUE_OVERRIDE, EXCLUDE)
    assert trials[["pid", "session"]].drop_duplicates().shape[0] == 18
    s = trials[(trials.pid == "MET059") & (trials.session == 2)]
    assert (s.kind == "base").sum() == 16 and (s.kind == "br").sum() == 56  # 2 filt x 8; 2 filt x 2 rep x 14
    assert sorted(s[s.kind == "br"].blue.unique()) == list(range(0, 2211, 170))
    off = trials[(trials.pid == "MET055") & (trials.session == 2) & (trials.kind == "br")]
    assert np.allclose(sorted(off.blue.unique()), np.linspace(0, 1700, 14))
    assert trials[(trials.pid == "MET052") & (trials.session == 1) & (trials.filt == "YF") & (trials.rep == 2)].empty

def test_load_trials_L_suffix_and_duplicates(tmp_path):
    shutil.copy(BR_DIR / "MET059b.mat", tmp_path / "MET059bL.mat")
    assert set(map(tuple, load_trials(tmp_path)[["pid", "session"]].drop_duplicates().values)) == {("MET059", 2)}
    shutil.copy(BR_DIR / "MET059b.mat", tmp_path / "MET059b.mat")
    with pytest.raises(ValueError, match="MET059"):
        load_trials(tmp_path)

def test_load_trials_empty_folder_raises(tmp_path):
    with pytest.raises(FileNotFoundError, match=str(tmp_path)):
        load_trials(tmp_path)
```

- [ ] **Step 2: Run, expect FAIL (module missing)**
Run: `uv run pytest blueredLinear/tests -q`

- [ ] **Step 3: Implement the two functions in `blueredLinear/scripts/brtest.py`**, with a module docstring describing the `.mat` layout (runs, baselines, runData) and each function's docstring. Tests import via `sys.path.insert(0, <repo>/blueredLinear/scripts)`, same as other projects' tests.

- [ ] **Step 4: Run, expect PASS**
Run: `uv run pytest blueredLinear/tests -q` -> `4 passed`

### Task 2: Notebook opening cells

**Files:**
- Create: `blueredLinear/notebooks/05_brtest_11DEC26.ipynb`

**Interfaces:**
- Consumes: `brtest.load_trials` (Task 1); `loader.load_fm100_raw(path)`, `scores.build_scores(df)`.
- Produces (notebook variables later cells use): `trials`, `sessions` (one row per `(pid, session)` with `TES, PES_RG, PES_BY`), `BLUE = np.arange(0, 1701, 170)`.

Cells, in order:
1. Markdown: title, purpose (one paragraph), "change only the next cell", data layout summary.
2. Code, config: `BR_DIR`, `FM100_FILE` (comment: may be named `repeatedSessions.txt`; the loader skips the first line, a duplicated-row export glitch).
3. Markdown: draft documentation of `BLUE_OVERRIDE` (MET055 s2 ran 14 steps over 0-1700 instead of 0-2210) and `EXCLUDE` (MET052 s1 `BR_YF_2` has 10 of 11 steps, missing step unknown, so the rep is dropped), with a placeholder line for Sebastian's context.
4. Code: `BLUE_OVERRIDE`, `EXCLUDE`.
5. Code: imports (`sys.path.append("../scripts")`, `sys.path.append("../../standardizedScores/FM100/scripts")`), load `trials`.
6. Code: FM100 match: `build_scores(load_fm100_raw(FM100_FILE))`, keep `sub_id, session, TES, PES_RG, PES_BY`, left-merge onto blue/red sessions by `(pid, session)`; print sessions without FM100.
7. Code: load check: table of sessions (pid, session, number of BR steps per filter, FM100 scores).

- [ ] **Step 1: Build the notebook** (nbformat via a short script, or by hand).
- [ ] **Step 2: Execute it**
Run: `uv run jupyter nbconvert --to notebook --execute --inplace blueredLinear/notebooks/05_brtest_11DEC26.ipynb`
Expected: no error; cell 6 prints an empty list (all 18 sessions have FM100); cell 7 shows 18 rows, 14 steps for MET056-MET059 sessions and MET055 s2, 11 for the rest.

### Task 3: Plan file

**Files:**
- Modify: `PLANblueredLinear.md` (new milestone section)

- [ ] **Step 1:** Add "M5. Collaborator notebook `05_brtest_11DEC26`" with checkboxes: helper + tests, opening cells, normalization and plots (added cell by cell, to be listed as agreed). Link the spec.
