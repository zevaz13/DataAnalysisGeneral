# Blue/red linear: collaborator notebook `05_brtest_11DEC26` (design)

## Intent
A notebook a collaborator can open first to work with the blue/red linear
data, without having to find their way around the rest of the repo. They
have the repo and a copy of the same raw data; they should be able to run
it after changing only the paths in the first cell. Built cell by cell with
Sebastian, who reviews and edits each step.

## Goals / non-goals
- Goal: one notebook, readable top to bottom; paths in one place.
- Goal: same data and same session fixes as `04` (`BLUE_OVERRIDE` for
  MET055 s2, `EXCLUDE` for MET052 s1 YF rep 2).
- Non-goal: copying `04`. It is a reference for ideas only.
- Anti-goal: logic scattered across repo modules the collaborator has to
  hunt down.

## Approaches
1. Everything in the notebook: config cell, load cell, analysis/plot cells.
2. Small helper module `blueredLinear/scripts/brtest.py` + thin notebook.
3. Copy and trim `04` (rejected: carries `04`'s history and clutter).

Picked: 1 and 2 combined. `brtest.py` only loads the raw data (the `.mat`
files into one tidy table), short and documented. Normalization, analysis
and plots stay in the notebook; normalization is something Sebastian wants
to explore there, and functions for it may be written in the notebook later.

## Decided
- File: `blueredLinear/notebooks/05_brtest_11DEC26.ipynb`.
- First cell: the names to change: `BR_DIR` (raw `.mat` folder) and
  `FM100_FILE` (`repeatedSessionsPY.txt` here; may be `repeatedSessions.txt`
  on the collaborator's PC). On this PC both point at the existing files.
- Session fixes (`BLUE_OVERRIDE`, `EXCLUDE`) are in code, each preceded by a
  markdown cell that documents them (drafted by Claude, context added by
  Sebastian).
- `.mat` names: `METxxx[b|c][L].mat`. A trailing `L` (the collaborator's
  usual naming, e.g. `MET000L.mat`) is ignored; no suffix = session 1,
  `b` = 2, `c` = 3.
- No groups in these analyses. Sessions matter: blue/red sessions and FM100
  rows are matched by name (subject id + session suffix). The notebook prints
  any blue/red session without an FM100 row.
- FM100 scores come from the repo's existing FM100 scripts (the
  collaborator has the repo); its loader takes the file path as an argument.
- Content beyond loading is decided cell by cell in conversation.

## Left to the builder (my calls)
- Plotting stays in the notebook.
- FM100 loader still reads group labels from `ssveps/files/metadata.csv`
  (part of the repo, no path to change); the notebook drops those columns.
- The FM100 loader skips the file's first line (a duplicated-row export
  glitch). Assumed to hold for the collaborator's copy (same data); noted in
  the first cell.
- FM100 names with an `L` suffix are not handled (none exist today).
