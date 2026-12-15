# Blue/red linear (BRtest) findings

Living summary. Update the "Current results" section and add a line to the
log each time new participants are added. Plan and checklist:
`PLANblueredLinear.md`. Design: `docs/superpowers/specs/2026-11-12-blueredlinear-brtest-design.md`.
Notebook: `blueredLinear/notebooks/04_brtest_fm100.ipynb` (re-run all cells
after adding data). Running it also regenerates the figures below
(`docs/figures/brlinear_*.png`).

## Experiment

- Blue (0-1700 DAC, 11 steps of 170) flickers at 10 Hz against fixed red
  (1800 DAC). 3 s stimulus, 750 ms gap.
- Blue grid change: from MET056 on, 14 steps of 170 over 0-2210. The first 11
  are the old grid; the upper register is extended. All cross-session
  analyses use the common 0-1700 grid.
- **MET055 session 2 setup error:** 14 steps linearly spaced over 0-1700
  (~131 apart; the upper limit was not raised to 2210). Only 0 and 1700 fall
  on the common grid. This session is plotted at its true blue levels and left
  out of every step-aligned and window analysis (see its section below).
- Runs per session, in order: red baseline NF (8 trials, red vs blue 0),
  BR NF rep 1, BR NF rep 2, red baseline YF, BR YF rep 1, BR YF rep 2. Each
  BR run starts with 2 non-flickering red trials.
- YF = yellow filter that blocks blue, minimally affects red.
- Blue 1360 is the measured luminance match to red 1800.
- Two sessions about one week apart (file suffix `b` = session 2).
- Each value is an FBCCA score on a 3 s epoch (not an amplitude): chance
  level is ~0.6-0.8 (non-flicker trials), and the scale saturates.

Hypotheses:
1. Intact blue vision -> NF and YF curves differ; blue deficit -> they
   converge. Should follow the FM100 blue-yellow score (PES_BY, higher = worse).
2. NF curve has its minimum near 1360 (luminance match).

## Methods

- `norm` = score / baseline, baseline = median of the same participant x
  session x filter's 8-trial base run (NF by `base_NF`, YF by `base_YF`).
  1 = as strong as red vs nothing. Mean instead of median changes per-condition
  baselines by < 0.08 and correlations by <= ~0.15.
- The two reps are averaged per step.
- Windows on the blue axis: `mean` = all 11 steps, `low` = 0, 170, 340,
  `high` = 1360, 1530, 1700.
- Correlations: Spearman, over sessions and over participants (sessions
  averaged first). Bootstrap CIs resample participants. ICC(A,1): two-way
  random, absolute agreement, single measurement.
- MET052 session 1 `BR_YF_2` has 10 steps (which one is missing is unknown);
  only rep 1 is used for that condition.

## Current results

Data as of 2026-12-15: 10 participants (MET050-MET059, all CTR, age > 50),
19 sessions, 9 with both sessions. MET055 session 2 is off-grid, so the
analyses below use 18 sessions and 8 two-session pairs (FM100 ICC: 9
pairs). MET056, MET058 and MET059 (both sessions each) and MET057 (14
steps, 0-2210) enter every analysis through their first 11 steps; their
1870-2210 steps are in the per-session plots only. PES_BY range 12-106. All p-values
uncorrected; many tests were run. Treat everything as leads.

### Data quality
- The blue = 0 step falls inside its baseline's min-max in 62/75 reps, but
  sits in the lower half of the baseline trials more often than not.
- MET050 barely responds (baseline ~0.73 vs non-flicker ~0.63).
- Rep 1 vs rep 2 agreement per step is weak.


![Raw FBCCA curves per session](figures/brlinear_raw_curves.png)
Raw FBCCA score per session (columns = participants, rows = sessions). Gray =
NF, gold = YF; solid = rep 1, dashed = rep 2. Shaded band = min-max of the
8 baseline trials, dash-dot = baseline median, dotted = non-flicker floor.

![Anchor check](figures/brlinear_anchor.png)
Anchor check. Box + dots = the 8 baseline trials; X = the blue = 0 step of
each rep (same stimulus).

### M1. NF vs YF against FM100 blue-yellow
- NF sits above YF at almost every step.
- The YF curve carried most of the FM100 relation (better blue-yellow ->
  YF drops further below its baseline at high blue). Since MET056 session 2
  no feature is significant (YF high +0.14, p = 0.59 over sessions; +0.21,
  p = 0.56 over participants). The gap features have the opposite sign
  over sessions from what hypothesis 1 predicts, all near 0.

| Feature vs PES_BY | rho sessions (p), n = 18 | rho participants (p), n = 10 | before MET058b (n = 17 / 10) |
|---|---|---|---|
| YF mean | +0.09 (0.72) | +0.31 (0.39) | +0.17 (0.51) / +0.25 (0.49) |
| YF high | +0.14 (0.59) | +0.21 (0.56) | +0.22 (0.41) / +0.15 (0.68) |
| NF - YF mean | +0.17 (0.50) | -0.19 (0.60) | +0.07 (0.78) / -0.20 (0.58) |
| NF - YF high | +0.10 (0.68) | -0.15 (0.68) | +0.05 (0.86) / -0.13 (0.73) |

- MET056 session 2 (PES_BY 22, still among the best) has the highest YF
  high of all sessions (1.19) and the most negative gap (high -0.39): the
  opposite of what hypothesis 1 predicts for good blue-yellow vision. Part
  of this is a low YF baseline that session (median 0.96 vs 1.14 in
  session 1).
- MET057 (PES_BY 65, mid-range) has a low YF at high blue (0.69), which
  is not what its mid-range PES_BY predicts.
- MET059 (PES_BY 27, good) has NF and YF almost on top of each other
  (gap mean 0.01, high 0.02): hypothesis 1 predicts a large gap for good
  blue-yellow vision.
- MET058 (PES_BY 55, mid-range) has YF above NF at most steps (gap mean
  -0.09, high -0.11, third lowest), driven by a NF that sits below baseline
  throughout (NF mean 0.82, second lowest after MET056 session 2).
- MET059 session 2 (PES_BY 12, best of all sessions) has YF above NF (gap
  mean -0.07, high -0.10, fourth lowest), again driven by a NF below
  baseline throughout (NF mean 0.83, third lowest).
- MET058 session 2 (PES_BY 92, second worst of all sessions) has a clear
  positive gap (mean 0.27, high 0.27; NF at or above baseline, YF below).
  Its session 1 (PES_BY 55) had a negative gap. Hypothesis 1 predicts the
  gap shrinks as blue-yellow gets worse; MET058 went the other way.
- Dropping MET050: YF high +0.01 (0.97), gap high +0.21 (0.44).
- Participant-level rhos barely move for the gap (MET056's two sessions
  average to a similar point), but sessions now carry no signal. The
  relation was carried by the 11-step sessions; both 14-step participants
  (MET056, MET057) go against it.


![NF and YF curves colored by PES_BY](figures/brlinear_curves_by_pesby.png)
Normalized curves, one line per session, darker = worse PES_BY. Rows: all
sessions, session 1, session 2.

![Heatmaps](figures/brlinear_heatmaps.png)
Rows = sessions sorted by PES_BY (best on top), columns = blue step. NF and
YF centered at 1 (red = above baseline), NF - YF centered at 0 (red = NF
above YF).

![YF features vs PES_BY](figures/brlinear_YF_vs_pesby.png)
YF mean / low / high vs PES_BY. Filled = session 1, open = session 2, lines
join a participant's sessions.

![NF - YF gap features vs PES_BY](figures/brlinear_gap_vs_pesby.png)

![NF features vs PES_BY](figures/brlinear_NF_vs_pesby.png)

![Per-step rho](figures/brlinear_step_rho.png)
Exploratory: at each blue step, Spearman rho between NF - YF and PES_BY
across sessions. Band = participant-bootstrap 95% CI. Below 0 = smaller gap
with worse blue-yellow score.

### M2. Minimum at 1360?
- NF: no dip. Contrast 1360 - mean(0, 1700) = +0.05, 95% CI [+0.02, +0.07];
  1360 is higher than the ends.
- YF: -0.08, 95% CI [-0.13, -0.02], 99.6% of bootstraps below 0 (99.5% before
  MET058b, 98% before
  MET059b, 97% before MET058; 99% before MET059 and MET056b; 97% before
  MET057, 90% before MET056). MET059 session 2 (YF 0.88 at 1360 vs 0.99 /
  1.00 at the ends) moved the upper bound clearly below 0 (-0.018); MET058
  session 2 (YF 0.73 at 1360, its lowest on-grid step) keeps it there. Still a
  lead: one bootstrap over 10 participants, uncorrected.
- Per-session minima land almost anywhere along the blue axis.
- Lead: the pooled YF curve shows two shallow dips, ~510 and ~1360. NF is
  flatter.


![Pooled curves](figures/brlinear_pooled_curves.png)
Thick line = mean of participants (sessions averaged first), band =
participant-bootstrap 95% CI, thin lines = individual sessions (color =
participant). Dashed vertical = 1360.

![Contrast at 1360](figures/brlinear_contrast_1360.png)
Value at 1360 minus the mean of 0 and 1700, per session (color/marker =
participant, filled = session 1, open = session 2). Square + bar =
participant-bootstrap mean and 95% CI.

### M3. Session repeatability (n = 8)

| ICC(A,1) [95% CI] | mean | low | high |
|---|---|---|---|
| NF | 0.07 | not meaningful* | 0.39 [-0.45, 0.85] |
| YF | 0.62 [-0.11, 0.91] | 0.80 [0.26, 0.96] | 0.16 |
| NF - YF | 0.15 | 0.43 | 0.17 |
| PES_BY (FM100), n = 9 | 0.68 | | |

Before MET058b (n = 7): NF mean 0.46, NF high 0.62 [-0.03, 0.92], YF mean
0.65 [-0.05, 0.93], YF low 0.82, YF high 0.21, gap 0.48 / 0.61 / 0.39,
PES_BY 0.73 (n = 8).

Before MET059b (n = 6): NF mean 0.58, NF high 0.77 [0.12, 0.96], YF mean
0.71 [0.04, 0.95], YF low 0.83, YF high 0.26, gap 0.48 / 0.66 / 0.38,
PES_BY 0.71 (n = 7).

Before MET056b (n = 5): NF mean 0.05, NF high 0.53, YF mean 0.84
[0.20, 0.98], YF low 0.80, YF high 0.58, gap 0.09 / 0.23 / -0.04, PES_BY
0.66 (n = 6).

\* Under NF, blue 0-340 is nearly the baseline stimulus, so `norm` ~1 for
everyone; there is no between-person spread to repeat.

- MET056 is the sixth pair and it moves almost every ICC, a sign of how
  small n is. Its NF is low in both sessions (high 0.77 / 0.79, the two
  lowest of all), so NF ICCs rise (high 0.53 -> 0.77, mean 0.05 -> 0.58)
  and so do the gap ICCs. Its YF high goes 0.82 -> 1.19, so YF high drops
  (0.58 -> 0.26).
- MET059 is the seventh pair. Its NF level drops between sessions (high
  1.02 -> 0.81, the largest NF level change of any pair, mean |s1 - s2|
  0.16), so NF ICCs fall back (high 0.77 -> 0.62, mean 0.58 -> 0.46); no NF
  ICC CI excludes 0 now. YF moves less (mean 0.71 -> 0.65).
- MET058 is the eighth pair. Its NF flips from below baseline (session 1,
  mean 0.82) to above it (session 2, mean 1.09): mean |s1 - s2| 0.26, the
  largest of any pair (MET059 was 0.16). NF ICCs collapse (mean 0.46 ->
  0.07, high 0.62 -> 0.39) and the gap ICCs follow (high 0.39 -> 0.17). YF
  barely moves (mean 0.65 -> 0.62, low 0.82 -> 0.80).
- YF low (0.80) stays the most repeatable feature and the only one whose CI
  excludes 0. FM100 PES_BY sits in the same range (0.68).
- Per-step ICC: NF at most 0.42 (1530), negative from 0 to 680. YF
  0.53-0.57 at 170, 510 and 1020, below 0 at 1360. CIs span roughly -0.96 to
  0.90.
- Lead: NF curve *shape* repeats better across sessions than YF (mean
  s1-vs-s2 rho 0.20 vs -0.08; MET058 NF 0.17); level differences are now
  larger under NF (mean |s1 - s2| 0.133 vs 0.117), driven by MET058.
- FM100 practice effect: participants tend to score better on session 2.
  Pairing is within session.


![Session 1 vs session 2](figures/brlinear_sessions.png)
Session 1 vs session 2 for every feature and PES_BY. Identity line = perfect
repeat.

![Per-step ICC](figures/brlinear_step_icc.png)
ICC(A,1) per blue step with 95% CIs. Dotted lines at 0.5 and 0.75.

### MET055 session 2 (setup error, off-grid)
Assessed in the last section of `04_brtest_fm100.ipynb`.
- The run is usable as data: interpolating it onto the common grid and
  averaging its own in-range steps give window features within ~0.04 of each
  other.
- YF repeats across MET055's sessions (mean 0.79 vs 0.76). Added as a
  ninth pair (interpolated), YF ICCs hold or rise: mean 0.62 -> 0.71, high
  0.16 -> 0.35.
- NF does not: session 2 NF sits below baseline above ~900 DAC (0.72-0.87;
  below every on-grid session from ~1300 up) and the NF - YF gap collapses
  (high 0.44 -> 0.01). Part of it is a higher NF baseline (median 1.24 vs
  0.97); raw NF at high blue is also lower. PES_BY barely moves (15 -> 18).
  Added as a pair, NF ICCs drop (high 0.39 -> 0.19).
- Decision for now: kept out of the main analyses. Its YF features can be
  used via interpolation if a larger n is needed.

### MET056 (first session on the 0-2210 grid)
- PES_BY 16 (second best). Baseline medians NF 1.38, YF 1.14, in the usual
  range (MET051-MET054: 1.2-1.5).
- NF sits below baseline at almost every step (norm 0.73-1.00) and falls
  from ~850 up; at 1360-1700 (0.80, 0.76, 0.73) it is the lowest of every
  on-grid session (others 0.81-1.21). YF dips to 0.76 at 1360-1530 and comes
  back. Result: the NF - YF gap is negative at 1700 (0.74 vs 0.94).
  Per-session minimum: NF 1700, YF 1360.
- Extended steps (norm, NF / YF): 1870 0.82 / 1.04, 2040 0.97 / 0.95,
  2210 0.82 / 1.16. YF climbs back above baseline past 1700; NF stays below.
  One session, so no pooled curve above 1700 yet.
- Lead: the two sessions recorded with 14-step runs (MET055b, MET056, one
  day apart) are the only ones with NF this far below baseline at high blue.
  Worth checking whether anything else in the setup changed with the new
  run length (stimulus order, timing, calibration) before reading this as a
  property of the participants. MET057 (below) partly follows the pattern.

### MET057 (second session on the 0-2210 grid)
- CTR, PES_BY 65 (TES 128; only MET050 and MET051 session 2 score worse
  among BRtest sessions). Baseline medians NF 1.46, YF 1.30, usual range.
- NF drifts down from ~1000 up (0.78-0.86 at 1020-1700); NF high 0.84 is the
  second lowest of the on-grid sessions after MET056 (0.77); the eleven
  11-step sessions span 0.87-1.20. YF falls further (0.65-0.72 at 1360-1700),
  so unlike MET056 the NF - YF gap stays positive (high 0.16).
  Per-session minimum: NF 1190, YF 1530.
- Extended steps (norm, NF / YF): 1870 0.81 / 0.66, 2040 0.72 / 0.66,
  2210 0.82 / 0.75. Both stay below baseline past 1700 (MET056's YF climbed
  back above 1).
- All three 14-step sessions (MET055b, MET056, MET057) now have the lowest NF
  at high blue. The setup-change check above is more pressing.

### MET056 session 2 (first repeat on the 0-2210 grid)
- PES_BY 22 (session 1: 16; TES 24 -> 56). Baseline medians NF 1.16,
  YF 0.96, both lower than session 1 (1.38, 1.14).
- NF is below baseline at every step (norm 0.70-0.84), mostly lower than
  session 1 below 1300 and similar above (high 0.79 vs 0.77). The pattern repeats a
  week later, so for MET056 it is stable. It is still confounded with the
  14-step setup: every 14-step session shows it.
- YF is the opposite of session 1: above baseline at about half the steps
  and highest at high blue (1.11-1.32 at 1360-1700; YF high 1.19, highest of all
  sessions). The NF - YF gap is negative throughout (high -0.39, lowest of
  all). Per-session minimum: NF 1020, YF 680.
- Extended steps (norm, NF / YF): 1870 0.79 / 0.96, 2040 0.90 / 0.99,
  2210 0.80 / 1.06. Close to session 1 (0.82 / 1.04, 0.97 / 0.95,
  0.82 / 1.16): the 1870-2210 steps repeat better than the low-blue YF.
- This is the first two-session pair above 1700 (one participant), so still
  no pooled curve there.

### MET059 (third participant on the 0-2210 grid)
- CTR, PES_BY 27 (TES 44, PES_RG 16). Baseline medians NF 1.30, YF 1.30,
  usual range. Anchor: blue = 0 inside the baseline range in all 4 reps.
- Both curves stay at baseline across the whole axis (norm NF 0.95-1.08,
  YF 0.83-1.06). NF high 1.02, YF high 1.00, gap high 0.02. Per-session
  minimum: NF 510, YF 340.
- Extended steps (norm, NF / YF): 1870 1.00 / 0.89, 2040 1.08 / 0.99,
  2210 1.06 / 1.00. NF stays at baseline past 1700.
- **First 14-step session without the low NF at high blue.** MET055b,
  MET056 (both sessions) and MET057 had NF high 0.77-0.84; MET059 is 1.02,
  inside the 11-step range (0.87-1.20). This argues against a setup artifact
  of the 14-step runs as the sole cause of that pattern, though one session
  does not settle it.

### MET058 (fourth participant on the 0-2210 grid)
- CTR, PES_BY 55 (TES 100, PES_RG 45). Baseline medians NF 0.95, YF 1.13:
  the NF baseline is the second lowest after MET050. Anchor: blue = 0
  inside the baseline range in 3 of 4 reps.
- NF below baseline at every one of the 14 steps (norm 0.70-0.92); YF
  0.86-1.02. NF high 0.81, YF high 0.91, gap high -0.11. Per-session
  minimum: NF 850, YF 1360.
- Extended steps (norm, NF / YF): 1870 0.75 / 0.79, 2040 0.76 / 0.85,
  2210 0.79 / 0.79. Both stay below baseline past 1700.
- **Back to the low NF at high blue.** Five of six 14-step sessions
  (MET055b, MET056 both, MET057, MET058) have NF high 0.77-0.84; MET059
  (1.02) is the exception. The 11-step range is 0.87-1.20. The setup-change
  explanation is open again, but MET058's NF is low at every step, not only
  at high blue, so a low-NF day is as likely as a high-blue effect.

### MET059 session 2 (second repeat on the 0-2210 grid)
- PES_BY 12 (session 1: 27; TES 44 -> 24), the best PES_BY of all
  sessions. Baseline medians NF 1.18, YF 1.16, a bit lower than session 1
  (1.30, 1.30), usual range. Anchor: blue = 0 inside the baseline range in
  the two YF reps; both NF reps sit at or below the lowest baseline trial
  (0.91 and 1.09 vs baseline 1.09-1.37).
- NF below baseline at every one of the 14 steps (norm 0.76-0.90), already
  at blue = 0 (0.84). YF 0.80-1.00. NF high 0.81, YF high 0.91, gap high
  -0.10. Per-session minimum: NF 1530, YF 1190.
- Extended steps (norm, NF / YF): 1870 0.86 / 0.83, 2040 0.79 / 0.97,
  2210 0.82 / 0.93. Session 1 was 1.00 / 0.89, 1.08 / 0.99, 1.06 / 1.00.
- **The exception now has the pattern too.** MET059 session 1 was the only
  14-step session without the low NF at high blue; session 2 has it (NF high
  0.81, inside the 0.77-0.84 range of the other 14-step sessions). Six of
  seven 14-step sessions now show it.
- The setup did not change between MET059's sessions, so the low NF is a
  property of the session, not of the 14-step runs alone. And as with
  MET058, it is low at every step, including blue = 0, which is the same
  stimulus as the baseline run. That points to a drop in NF response
  between the baseline run and the BR runs (a run-level offset), not to a
  blue-dependent effect. Worth checking in the other low-NF sessions
  whether the blue = 0 step is also below baseline.

### MET058 session 2 (third repeat on the 0-2210 grid)
- PES_BY 92 (session 1: 55; TES 100 -> 128, PES_RG 45 -> 36): worse on the
  second session; second worst PES_BY of all sessions (after MET050
  session 1, 106). Baseline medians NF 0.91, YF 1.27 (session 1: 0.95, 1.13):
  NF baseline low again. Anchor: blue = 0 inside the baseline range in 3 of
  4 reps (YF rep 2 sits just under the lowest baseline trial, 0.97 vs 0.98).
- The opposite of session 1. NF at or above baseline at every one of the 14
  steps (norm 0.97-1.30, peak 1.30 at 510), YF below baseline at every step
  (0.63-0.90). NF high 1.06, YF high 0.79, gap high +0.27 (session 1:
  0.81, 0.91, -0.11). Per-session minimum: NF 1530, YF 1360 (on-grid).
- Extended steps (norm, NF / YF): 1870 1.06 / 0.77, 2040 1.05 / 0.63,
  2210 1.07 / 0.74. Session 1 was 0.75 / 0.79, 0.76 / 0.85, 0.79 / 0.79.
- **The low-NF pattern is a session property.** MET059 had it in session 2
  only, MET058 in session 1 only, on the same 14-step setup; only MET056
  has it in both sessions. Six of eight 14-step sessions now show it.
  MET058's NF baseline was low in both sessions (0.95 / 0.91), so the
  low-NF session is not a baseline artifact: what changed is the BR runs
  relative to the baseline run (blue = 0 norm 0.90 in session 1, 0.98 in
  session 2).
- MET058 is also the clearest within-person check of hypothesis 1 so far:
  PES_BY got worse (55 -> 92) while the NF - YF gap grew (-0.11 -> +0.27),
  the opposite of the predicted direction.

## Open questions

- Which blue step is missing in MET052 session 1 `BR_YF_2`.
- Is the YF dip structure (~510, ~1360) related to the filter's transmission
  at each blue setting? Compare with `light_meter/` measurements.
- M4: reprocess raw EEG to improve SNR (FBCCA settings, TRCA, spatial
  filters; artifact handling without ICA). Waiting on raw EEG.

## Log

- 2026-11-12: first analysis, 6 participants / 11 sessions (MET050-MET055,
  MET055 session 1 only).
- 2026-11-17: MET055 session 2 added (14 steps over 0-1700 by mistake;
  off-grid, assessed separately). Main results unchanged; FM100 PES_BY ICC
  0.50 -> 0.66 with the sixth pair. Notebook now handles 14-step sessions
  (0-2210) for MET056 on.
- 2026-11-18: MET056 session 1 added, first on the 0-2210 grid (first 11
  steps on the common grid). YF high vs PES_BY holds (+0.63, p = 0.028);
  YF mean and the NF - YF gap weaken (gap high -0.58 -> -0.35). ICCs
  unchanged (no second session yet).
- 2026-11-19: MET057 session 1 added (14 steps, 0-2210; PES_BY 65). YF high
  vs PES_BY holds over sessions (+0.58, p = 0.037), not over participants
  (+0.57, p = 0.14). YF dip at 1360 now has a CI below 0. MET057's NF is also
  below baseline at high blue: all three 14-step sessions share this.
- 2026-11-25: MET056 session 2 added (14 steps, 0-2210; PES_BY 22). NF
  below baseline again; YF above baseline at high blue. No feature vs
  PES_BY is significant any more (YF high +0.58 -> +0.36, p = 0.21 over
  sessions). Sixth ICC pair: NF ICCs rise (high 0.77), YF high drops
  (0.26); FM100 PES_BY ICC 0.71 (n = 7).
- 2026-12-03: MET059 session 1 added (14 steps, 0-2210; PES_BY 27). NF and
  YF both flat at baseline (gap ~0). First 14-step session whose NF is not
  below baseline at high blue. FM100 relations weaken further (YF high +0.28,
  p = 0.32); YF dip at 1360 CI now reaches 0 ([-0.14, +0.00]). ICCs
  unchanged (no new pair).
- 2026-12-10: MET058 session 1 added (14 steps, 0-2210; PES_BY 55). NF
  below baseline at all 14 steps (high 0.81), YF above NF (gap high
  -0.11). Five of six 14-step sessions now show the low NF at high blue.
  FM100 relations unchanged or weaker (YF high +0.26, p = 0.32). YF dip at
  1360 CI back below 0 ([-0.13, -0.00]). ICCs unchanged (no new pair).
- 2026-12-11: MET059 session 2 added (14 steps, 0-2210; PES_BY 12). NF
  below baseline at all 14 steps (high 0.81), including blue = 0, after a
  flat session 1. Six of seven 14-step sessions now show the low NF at high
  blue. Seventh ICC pair: NF ICCs drop (high 0.77 -> 0.62), YF low holds
  (0.82); FM100 PES_BY ICC 0.73 (n = 8). FM100 relations stay null (YF high
  +0.22, p = 0.41). YF dip at 1360 CI clearly below 0 ([-0.14, -0.02]).
- 2026-12-15: MET058 session 2 added (14 steps, 0-2210; PES_BY 55 -> 92).
  NF at or above baseline at all 14 steps (high 1.06) after a low-NF
  session 1; YF below baseline (gap high -0.11 -> +0.27). Six of eight
  14-step sessions show the low NF; MET058 and MET059 each show it in one
  session only. Eighth ICC pair: NF ICCs collapse (mean 0.46 -> 0.07, high
  0.62 -> 0.39), YF low holds (0.80); FM100 PES_BY ICC 0.68 (n = 9). FM100
  relations stay null (YF high +0.14, p = 0.59). YF dip at 1360 holds
  ([-0.13, -0.02]).
