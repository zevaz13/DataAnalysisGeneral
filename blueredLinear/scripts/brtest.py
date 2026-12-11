"""Load the blue/red linear (BRtest) raw data into one tidy table.

One MATLAB file per participant-session, named METxxx[b|c][L].mat: no
suffix = session 1, b = session 2, c = session 3; a trailing L is ignored.
Each file holds one variable, `testData`, a cell array of runs (structs):

- `name`: run name. `base_NF`, `base_YF`: 8 trials of red 1800 vs blue 0.
  `BR_NF_1`, `BR_NF_2`, `BR_YF_1`, `BR_YF_2`: the blue/red runs.
  NF = no filter, YF = yellow (blue-blocking) filter; 1/2 = repetition.
- `rawData`: every trial score of the run, in presentation order.
- `baselines` (BR runs only): the non-flicker trials of red 1800 (the
  leading trials, before blue starts changing).
- `runData`: the trials to analyze. Baseline runs: the 8 trials.
  BR runs: one score per blue step, blue rising by 170 DAC from 0
  (11 steps, 0-1700, up to MET055; 14 steps, 0-2210, from MET056 on).

Values are FBCCA scores on 3 s epochs. This module only loads; no
normalization.
"""

import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import loadmat

STEP = 170  # DAC spacing of the standard blue grid
FILTS = ("NF", "YF")
SESSION_SUFFIX = {"": 1, "b": 2, "c": 3}
NAME = re.compile(r"^(MET\d{3})([bc]?)L?$")


def parse_name(stem: str) -> tuple[str, int]:
    """File name without extension -> (participant id, session).
    MET059 -> (MET059, 1); MET059b -> (MET059, 2); MET059bL -> (MET059, 2)."""
    m = NAME.match(stem)
    if m is None:
        raise ValueError(f"unexpected BRtest file name: {stem}")
    return m.group(1), SESSION_SUFFIX[m.group(2)]


def load_trials(br_dir, blue_override: dict | None = None, exclude: set | None = None) -> pd.DataFrame:
    """Every trial of every METxxx*.mat in br_dir, one row per trial.

    Columns: pid, session, filt (NF/YF), kind, rep, trial, blue, raw.
    kind: "base" (baseline run trial; rep 0, trial 1-8), "lead" (non-flicker
    trial of a BR run), "br" (blue step of a BR run; blue in DAC).

    blue_override: {(pid, session): blue levels} for sessions whose blue
    steps are not 0, 170, 340, ... Default: index * 170.
    exclude: {(pid, session, filt, rep)} BR runs to leave out."""
    blue_override, exclude = blue_override or {}, exclude or set()
    files = sorted(Path(br_dir).glob("MET*.mat"))
    if not files:
        raise FileNotFoundError(f"no MET*.mat files in {br_dir}")

    rows, seen = [], {}
    for f in files:
        pid, session = parse_name(f.stem)
        if (pid, session) in seen:
            raise ValueError(f"{pid} session {session} appears twice: {seen[(pid, session)]} and {f.name}")
        seen[(pid, session)] = f.name
        runs = {r.name: r for r in loadmat(f, squeeze_me=True, struct_as_record=False)["testData"]}
        for filt in FILTS:
            rows += [dict(pid=pid, session=session, filt=filt, kind="base", rep=0, trial=i + 1, raw=v)
                     for i, v in enumerate(np.atleast_1d(runs[f"base_{filt}"].runData))]
            for rep in (1, 2):
                if (pid, session, filt, rep) in exclude:
                    continue
                run = runs[f"BR_{filt}_{rep}"]
                rows += [dict(pid=pid, session=session, filt=filt, kind="lead", rep=rep, raw=v)
                         for v in np.atleast_1d(run.baselines)]
                vals = np.atleast_1d(run.runData)
                blue = blue_override.get((pid, session), np.arange(len(vals)) * STEP)
                rows += [dict(pid=pid, session=session, filt=filt, kind="br", rep=rep, blue=b, raw=v)
                         for b, v in zip(blue, vals)]
    return pd.DataFrame(rows, columns=["pid", "session", "filt", "kind", "rep", "trial", "blue", "raw"])
