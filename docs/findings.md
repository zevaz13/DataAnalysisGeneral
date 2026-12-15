# Findings so far

Hi! This is a guided tour of everything we've learned from the color-vision
data so far, across all five ways we've looked at it. Nothing here is final
-- the point of this document is to give you a readable map of where things
stand today, with a direct link to the notebook behind every claim, so you
can open any of them, poke at the parameters, and push the story further
yourself. Treat every number below as an invitation to go check it in
context, not a conclusion to take on faith.

For the experimental background (what the stimulus is, why we're comparing
these particular measures), see `docs/experiment_summary.md`. This document
assumes that context and focuses on what we've actually found.

The figures below are generated straight from the raw data, same as every
number quoted around them -- `uv run python docs/make_figures.py`
regenerates all of them (here and in `docs/experiment_summary.md`) if the
underlying data or analysis changes.

## What changed when MET048 joined the deutan group

Every number in this document was re-run on 2026-09-18 after adding **MET048**
(deutan, one session, present in FM100, behavioral, and EEG). Deutan goes from
n=7 to n=8, and CVD overall from n=15 to n=16. To isolate what that one
subject does, every notebook was executed twice on otherwise identical data --
with and without MET048 -- and the "before" column below is that
without-MET048 run, not the older stored notebook outputs (those also predate
MET047's EEG data, which would blur the comparison).

| Result | Before (deutan n=7) | With MET048 (n=8) |
|---|---|---|
| EEG, protan vs deutan, cluster-based test: seeds (of 200) with a corrected-significant cluster, size variant | 173 | **0** |
| EEG, protan vs deutan, PC1 (Welch) | p=0.092 | p=0.64 |
| EEG, protan vs deutan, `ramp_slope_red` (Welch) | p=0.44 | p=0.38 |
| EEG, HC vs deutan, `ramp_slope_red` (Mann-Whitney) | p=0.048 | p=0.041 |
| EEG, CVD vs HC, trough runs off the grid: sensitivity, Fisher p | 73% (11/15), p=0.0019 | 75% (12/16), p=0.0010 |
| Behavioral, protan vs deutan, mean click location (Hotelling) | p=0.0042 | p=0.0061 |
| Behavioral, protan vs deutan, click-line orientation | p=0.0003, perfect separation | p=0.0002, perfect separation |
| Behavioral, protan vs deutan, `along_var` | p=0.072 | p=0.038 (uncorrected) |
| FM100, HC vs deutan, `VKS_Angle` | p=0.10 | p=0.32 |
| FM100 vs behavioral, type/axis, within CVD | r=0.557, p=0.031 (n=15) | r=0.559, p=0.029 (n=16) |
| FM100 vs EEG, type/axis, within deutan | r=0.661, p=0.034 (n=7) | r=0.629, p=0.028 (n=8) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0012 | p=0.0012 |

**Most results barely move -- the one that flips is the EEG protan-vs-deutan
cluster.** The behavioral separation, the FM100 group differences, the
CVD-vs-control EEG signal, and the three-way agreement all survive intact
(several get slightly stronger). But the seed-stable, spatially localized
protan/deutan difference in the EEG grid, which the previous version of this
document called the most solid subtype signal in the SSVEP data, disappears:
no seed out of 200 finds a corrected-significant cluster once MET048 is in.
A leave-one-out check says it really is this one participant: dropping
MET048 alone brings the cluster back (17 of 20 seeds), while dropping any of
the other 15 protan/deutan subjects one at a time leaves it at 0 of 20.

Why this participant: MET048 is a *mild* deutan on the FM100 (total error 100,
the lowest of the eight deutan subjects, whose others run 136-300; HC averages
55) and, at the same time, the strongest EEG responder in the whole CVD group
-- an overall response of 1.04 (percent change from baseline) against 0.1-0.5
for the other seven deutan subjects, and 5th highest out of all 45 subjects at
session 1 (some healthy controls respond just as strongly). In the
low-red/high-green corner where the old cluster lived, MET048 responds at 0.8,
as strongly as the strongest protan subjects, versus 0.1-0.3 for the other
deutan subjects. Nothing points to a recording problem, but one thing is worth
keeping in mind: MET048's baseline level is on the low side (0.66, about the
10th percentile of subjects, similar to MET046's), and a lower baseline makes
percent-change values larger for the same raw response. So this looks like a
real high-responder deutan participant, possibly amplified a little by the
normalization -- either way, exactly what a small sample can't absorb. The old cluster was also
borderline to begin with (its p-value at seed 0 was 0.046), so "stable across
seeds" turned out to mean "stably just under 0.05", not "large".

Two caveats on reading the rest of this document. First, MET047 (one session,
odd data, no group) is still in the EEG file with group `UNKNOWN`: it is
excluded from every group comparison, but the pooled "all subjects" EEG
analyses (n=46 for FM100-vs-EEG and PCA) include them. Second, the FM100
session-to-session reliability numbers in section 5 are computed on 20 paired
subjects, where the previous version said 19. That difference is **not** from
MET048 (it is identical with and without them) -- it comes from something else
that changed in the FM100 data since the previous run, and we couldn't tell
what from the data alone.

## What changed when MET049 joined the protan group

Every number in this document was re-run on 2026-09-30 after adding **MET049**
(protan, one session, present in FM100, behavioral, and EEG). Protan goes from
n=8 to n=9, and CVD overall from n=16 to n=17. As with MET048, the "before"
column below is the without-MET049 state, checked directly against the live
data rather than assumed from the previous write-up -- the ssveps-side numbers
came back exactly matching what was already written down here, which is a
useful sanity check on the document itself.

| Result | Before (protan n=8) | With MET049 (n=9) |
|---|---|---|
| EEG, protan vs deutan, cluster-based test: seeds (of 200) with a corrected-significant cluster, size variant | 0 | 0 |
| EEG, protan vs deutan, PC1 (Welch) | p=0.64 | p=0.62 |
| EEG, protan vs deutan, `ramp_slope_red` (Welch) | p=0.38 | p=0.33 |
| EEG, HC vs protan, `ramp_slope_red` (Mann-Whitney) | p=0.0019 | p=0.0015 |
| EEG, CVD vs HC, trough runs off the grid: sensitivity, Fisher p | 75% (12/16), p=0.0010 | 76.5% (13/17), p=0.0008 |
| Behavioral, protan vs deutan, mean click location (Hotelling) | p=0.0061 | p=0.0029 |
| Behavioral, protan vs deutan, click-line orientation | p=0.0002, perfect separation | p=0.0001, perfect separation |
| Behavioral, protan vs deutan, `along_var` | p=0.038 | p=0.046 |
| FM100, HC vs protan, `VKS_Angle` | p=0.013 | p=0.0066 |
| FM100 vs behavioral, type/axis, within CVD | r=0.56, p=0.029 (n=16) | r=0.54, p=0.031 (n=17) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0012 | p=0.0010 |

**Unlike MET048, nothing here flips.** Every result that was significant stays
significant, everything null stays null, and most of the already-strong
results get a little stronger rather than weaker -- the behavioral orientation
separation, the FM100 HC-vs-protan features, and the CVD-vs-control EEG
sensitivity all tightened. MET049's own trough fit runs off the grid
(`fitted_at_bound=True`), same as the typical CVD subject, which is exactly
why the sensitivity number moved the direction it did. The protan-vs-deutan
comparisons that were already underpowered (EEG PC1, EEG `ramp_slope_red`,
FM100 features) stay underpowered, moving a few points either way but not
crossing p=0.05 in either direction. In short: this addition behaved the way
you'd hope a new, unremarkable data point behaves -- it sharpens existing
signal instead of introducing a surprise, which is itself worth noting given
how much one participant (MET048) moved things just twelve days earlier.

## What changed since MET050 joined (healthy controls MET050-MET054)

Re-run on 2026-11-04 after adding six new healthy-control subject-sessions
across four updates: **MET050** (two sessions), **MET051** (second session,
`b`, on top of the first added with MET050), **MET052** (two), **MET053**
(one) and **MET054** (one), each present in FM100, behavioral and EEG
(MET053 and MET054 also in the blue/red linear test). HC goes from n=21 to
n=26 at EEG/FM100 session 1 and from n=23 to n=28 in the behavioral data;
22 subjects now have two EEG sessions, 16 of them HC. Protan, deutan, PD and
CVD are untouched. The "before" column is the state after MET049 (the last
section above), so rows that only involve CVD subjects are unchanged by
construction.

| Result | Before MET050 (HC n=21) | Now, with MET054 (HC n=26) |
|---|---|---|
| EEG, protan vs deutan, cluster-based test: seeds (of 200) with a corrected-significant cluster, size variant | 0 | 0 |
| EEG, protan vs deutan, PC1 (Welch) | p=0.62 | p=0.61 |
| EEG, protan vs deutan, `ramp_slope_red` (Welch) | p=0.33 | p=0.33 |
| EEG, HC vs protan, `ramp_slope_red` (Mann-Whitney) | p=0.0015 | p=0.0021 |
| EEG, HC vs deutan, `ramp_slope_red` (Mann-Whitney) | p=0.041 | **p=0.064** |
| EEG, CVD vs HC, trough runs off the grid: sensitivity, specificity, Fisher p | 76.5% (13/17), 81% (17/21), p=0.0008 | 76.5% (13/17), 77% (20/26), p=0.0013 |
| EEG, deutan vs HC, permutation cluster | p=0.007 (26 cells) | p=0.013 (22 cells) |
| EEG, protan trough residual beyond gain (one-sample t) | p=0.030 | p=0.007 |
| EEG, test-retest ICC of trough `depth` | 0.76 | 0.73 |
| Behavioral, protan vs deutan, mean click location (Hotelling) | p=0.0029 | p=0.0029 |
| Behavioral, protan vs deutan, click-line orientation | p=0.0001, perfect separation | p=0.0001, perfect separation |
| Behavioral, HC vs PD, mean click location (Hotelling) | p=0.0001 | p=0.0004 |
| Behavioral, HC vs PD, `along_var` (uncorrected) | p=0.034 | p=0.049 |
| Behavioral, PD vs HC within-session scatter (Mann-Whitney) | p=0.023 | **p=0.053** |
| Behavioral, HC session-to-session `centroid_green` ICC | 0.60 (p=0.0013) | 0.63 (p=0.0003) |
| FM100, HC vs protan, `VKS_Angle` | p=0.0066 | p=0.0044 |
| FM100, HC vs deutan, `VKS_Angle` | p=0.32 | p=0.31 |
| FM100, HC vs PD offset (95% CI, p, R²) | 1.04 ([0.32, 1.81], p=0.003, 0.50) | 0.94 ([0.22, 1.72], p=0.011, 0.54) |
| FM100 vs behavioral, severity (pooled) | r=0.73, p=0.0004 (n=49) | r=0.72, p=0.0002 (n=54) |
| FM100 vs behavioral, type/axis (pooled) | r=0.41, p=0.0029 (n=49) | r=0.40, p=0.0033 (n=54) |
| FM100 vs behavioral, type/axis, within CVD | r=0.54, p=0.031 (n=17) | r=0.54, p=0.031 (n=17) |
| FM100 vs EEG, severity (pooled) | not recorded | r=0.48, p=0.027 (n=51) |
| FM100 vs EEG, type/axis (pooled) | not recorded | r=-0.31, p=0.031 (n=51) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0010 | p=0.0012 (n=50) |

**Two results cross the line, both in the "less significant" direction.**
HC vs deutan on `ramp_slope_red` went from p=0.041 to p=0.064 (it crossed
with MET050-MET052 and has stayed above 0.05 since). More notably, **PD's
extra within-session click scatter is no longer significant**: it was
p=0.023 before MET050, 0.034 after MET053, and p=0.053 now (PD median
scatter 552 vs HC 323, still about 70% higher, but the rank test no
longer separates the groups). That one flipped with MET054 alone, so the earlier
"PD is significantly less consistent within a sitting" claim is now a trend
at n=8 vs 28, not a confirmed result. HC vs PD `along_var` is also
borderline (p=0.049, uncorrected).

Everything else keeps its status and moves a little. The CVD-vs-control EEG
classifier is still significant but its specificity fell from 81% to 77% as
controls were added (several controls' trough fits also run off the grid,
which the rule counts as a false positive); HC vs protan stays significant
but is less extreme; the FM100 HC-vs-PD offset is still real but weaker
(p=0.003 to 0.011). Two things got stronger: the FM100-vs-EEG type/axis
relationship (p=0.041 after MET053, now 0.031) and the HC-vs-protan FM100
`VKS_Angle` difference. The three-way concordance holds (p=0.0012); its weak
edge, clicks vs EEG, is r=-0.24, p=0.094 (n=50) and still not significant on
its own. Anything involving only protan and deutan subjects (cluster test,
PC1, behavioral orientation) cannot change from an HC-only addition and did
not. The deutan-vs-HC permutation cluster is still significant (p=0.013) and
grew from 21 to 22 cells.

New facts about the controls: **MET050 and MET051 are flagged by the FM100
outlier rule** (Tukey outlier on 4 of the 6 features each; MET051's total
error is 116 and 148 across their two sessions, against an HC median of
about 50), joining MET020. MET052, MET053 and MET054 are not flagged.
Dropping all three moves the FM100 offset from 0.94 to 1.07 (R² 0.54 to
0.48), so "PD = HC + a number" still does not depend on a few unusual
controls.

## What changed when MET053 added a second session (MET053b)

Re-run on 2026-11-09 after adding the second session of **MET053** (healthy
control): its EEG grid, 21 manual (behavioral) presses, FM100 and blue/red
linear test. No new subject, so every group `n` stays put: HC is still n=26 at
EEG/FM100 session 1 and n=28 behaviorally. What changes is session 2 --
23 subjects now have two EEG sessions (17 of them HC), 24 have two FM100
sessions, and HC has 25 subjects with two behavioral sessions. The "before"
column is the state after MET054 (the section above).

| Result | Before (after MET054) | Now, with MET053b |
|---|---|---|
| Behavioral, HC vs PD, `along_var` (uncorrected) | p=0.049 | **p=0.053** |
| Behavioral, HC vs PD, mean click location (Hotelling) | p=0.0004 | p=0.0004 |
| Behavioral, PD vs HC within-session scatter (Mann-Whitney) | p=0.053 (552 vs 323) | p=0.053 (552 vs 323) |
| Behavioral, HC session-to-session `centroid_green` ICC | 0.63 (p=0.0003, n=24) | 0.64 (p=0.0002, n=25) |
| EEG, test-retest ICC: `ramp_slope_red` / `gain` / trough `depth` | 0.85 / 0.89 / 0.73 (n=22) | 0.86 / 0.89 / 0.73 (n=23) |
| FM100, test-retest `VKS_Angle` circular r | 0.39 (p=0.12, n=23) | 0.34 (p=0.16, n=24) |
| FM100, HC vs PD offset (95% CI, p, R²) | 0.94 ([0.22, 1.72], p=0.011, 0.54) | 0.93 ([0.20, 1.72], p=0.011, 0.54) |
| FM100, outlier-flagged controls | MET020, MET050, MET051 | MET020, MET050 |
| FM100, offset after dropping flagged controls (R²) | 1.07 (0.48) | 1.03 (0.50) |
| FM100 vs behavioral, severity (pooled) | r=0.72, p=0.0002 (n=54) | r=0.71, p=0.0002 (n=54) |
| FM100 vs behavioral, type/axis (pooled) | r=0.40, p=0.0033 (n=54) | r=0.40, p=0.0029 (n=54) |
| FM100 vs EEG, severity (pooled) | r=0.48, p=0.027 (n=51) | r=0.48, p=0.026 (n=51) |
| FM100 vs EEG, type/axis (pooled) | r=-0.31, p=0.031 (n=51) | r=-0.32, p=0.026 (n=51) |
| Clicks vs EEG, type/axis (pooled) | r=-0.24, p=0.094 (n=50) | r=-0.24, p=0.090 (n=50) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0012 | p=0.0012 |

**One result crosses the line, in the "less significant" direction.** HC vs PD
`along_var` moved from p=0.049 to p=0.053, so of the three click-shape
features only `orientation_deg` (p=0.011) and `perp_var` (p=0.036) now
separate HC from PD; `along_var` was already described as borderline. Nothing
else changes status. Everything cross-sectional (session 1 EEG, every group
comparison, the protan/deutan cluster, PC1, the CVD-vs-control classifier,
the behavioral orientation separation) is untouched by construction, since
the new data is a second session of a subject already counted. The only
movements are in reliability (the extra HC pair nudges the EEG `ramp_slope_red`
and behavioral `centroid_green` ICCs up slightly and lowers FM100
`VKS_Angle`'s, which was already not significant) and in the pooled
FM100 correlations, which all drift by a hundredth or two in r.

A new fact about the controls: **MET051 is no longer flagged by the FM100
outlier rule** (Tukey outlier on 1 feature now, against 4 before). Nothing
about MET051's own scores changed -- the fences come from the whole control
group, and MET053's second session shifted them just enough. Only MET020 and
MET050 remain flagged, and dropping them leaves the offset at 1.03 (R² 0.50),
so "PD = HC + a number" still does not depend on a few unusual controls.

## What changed when MET054 added a second session and MET055 joined

Re-run on 2026-11-10 after adding the second session of **MET054** (healthy
control) and the first session of **MET055** (healthy control), each with
EEG, behavioral presses and FM100 (the blue/red linear test was added for
both too, plus the earlier MET053b and MET054 files that its notebook had
been missing). One new subject: HC goes from n=26 to n=27 at EEG/FM100
session 1 and from n=28 to n=29 in the behavioral data. Two-session
counts: 24 subjects now have two EEG sessions (18 HC), 25 have two FM100
sessions, and 26 HC have two behavioral sessions. Protan, deutan and PD are
untouched. The "before" column is the state after MET053b (the section
above), so a row that only involves protan and deutan cannot move.

| Result | Before (after MET053b) | Now, with MET055 |
|---|---|---|
| EEG, CVD vs HC, trough runs off the grid: sensitivity, specificity, Fisher p | 76.5% (13/17), 77% (20/26), p=0.0013 | 76.5% (13/17), 74% (20/27), p=0.0017 |
| EEG, HC vs protan, `ramp_slope_red` (Mann-Whitney) | p=0.0021 | p=0.0049 |
| EEG, HC vs deutan, `ramp_slope_red` (Mann-Whitney) | p=0.064 | p=0.10 |
| EEG, HC vs PD, `ramp_slope_red` (Mann-Whitney) | p=0.91 | p=1.0 (n=27 vs 6) |
| EEG, protan vs deutan: cluster test seeds (of 200) / PC1 (Welch) / `ramp_slope_red` (Welch) | 0 / p=0.61 / p=0.33 | 0 / p=0.61 / p=0.33 |
| EEG, deutan vs HC, permutation cluster | p=0.013 (22 cells) | p=0.012 (20 cells; a second 14-cell cluster at p=0.015) |
| EEG, protan vs HC, permutation cluster | not recorded | p=0.009 (19 cells; second cluster 10 cells, p=0.026) |
| EEG, protan trough residual beyond gain (one-sample t) | p=0.007 | p=0.007 |
| EEG, test-retest ICC: `ramp_slope_red` / `gain` / trough `depth` | 0.86 / 0.89 / 0.73 (n=23) | 0.86 / 0.89 / 0.73 (n=24) |
| Behavioral, HC vs PD, mean click location (Hotelling) | p=0.0004 | p=0.0004 |
| Behavioral, HC vs PD, `orientation_deg` / `along_var` / `perp_var` (uncorrected) | p=0.011 / **p=0.053** / p=0.036 | p=0.019 / **p=0.043** / p=0.047 |
| Behavioral, PD vs HC within-session scatter (Mann-Whitney) | **p=0.053** (552 vs 323) | **p=0.043** (552 vs 325) |
| Behavioral, HC session-to-session `centroid_green` ICC | 0.64 (p=0.0002, n=25) | 0.71 (p=0.00001, n=26) |
| Behavioral, HC session-to-session `along_var` ICC | 0.36 (p=0.022) | 0.42 (p=0.006) |
| FM100, test-retest `VKS_Angle` circular r | 0.34 (p=0.16, n=24) | 0.39 (p=0.10, n=25) |
| FM100, HC vs protan / HC vs deutan, `VKS_Angle` | p=0.0044 / p=0.31 | p=0.0039 / p=0.30 |
| FM100, HC vs PD offset (95% CI, p, R²) | 0.93 ([0.20, 1.72], p=0.011, 0.54) | 0.96 ([0.19, 1.77], p=0.008, 0.53) |
| FM100, outlier-flagged controls; offset after dropping them (R²) | MET020, MET050; 1.03 (0.50) | MET020, MET050; 1.05 (0.49) |
| FM100 vs behavioral, severity (pooled) | r=0.71, p=0.0002 (n=54) | r=0.72, p=0.0002 (n=55) |
| FM100 vs behavioral, type/axis (pooled) | r=0.40, p=0.0029 (n=54) | r=0.38, p=0.0047 (n=55) |
| FM100 vs behavioral, type/axis, within CVD | r=0.54, p=0.031 (n=17) | r=0.54, p=0.031 (n=17) |
| FM100 vs EEG, severity (pooled) | r=0.48, p=0.026 (n=51) | **r=0.44, p=0.056 (n=52)** |
| FM100 vs EEG, type/axis (pooled) | r=-0.32, p=0.026 (n=51) | **r=-0.28, p=0.0505 (n=52)** |
| FM100 vs EEG, type/axis, within deutan | r=0.63, p=0.028 (n=8) | r=0.63, p=0.028 (n=8) |
| Clicks vs EEG, type/axis (pooled) | r=-0.24, p=0.090 (n=50) | r=-0.25, p=0.073 (n=51) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0012 | p=0.0008 (n=51) |
| Clicks vs EEG individual-differences pairs (25 tests, FDR), pooled | none survives | **`orientation_deg` vs `ramp_slope_red` survives**: r=0.44, corrected p=0.035 (n=51) |

**Results move in both directions this time, and almost all of them sit
near the 0.05 line.** Toward *less* significant: the FM100-vs-EEG pooled
severity and type/axis relationships both lose their significance (p=0.056
and p=0.0505; they were p=0.026 each), HC vs deutan on `ramp_slope_red`
drifts further from significance (p=0.10), and HC vs protan weakens but stays
clearly significant (p=0.0049). The CVD-vs-control EEG classifier is still
significant, with specificity down to 74% as another control (MET055) was
added whose trough fit runs off the grid. Toward *more* significant: PD's
extra within-session click scatter (median 552 vs 325) is back under the line
(p=0.043, after p=0.053 with MET054 and p=0.023 originally), HC vs PD
`along_var` is significant again (p=0.043), and **one pair out of the 25
click-vs-EEG individual-differences tests now survives multiple-comparison
correction** for the first time: click-line orientation vs the EEG ramp slope
(r=0.44, corrected p=0.035, pooled across groups; no within-group set clears
it). It is the same pair that has led that table for a while, so what changed
is the sample, not the story. These flips back and forth show how little
separates a "significant" from a "borderline" result for this group of
measures at the current sample sizes: PD scatter and `along_var` have now
crossed 0.05 in both directions, depending on which control was added last.
The three-way concordance gets a little stronger (p=0.0008), and the weak edge
(clicks vs EEG, r=-0.25, p=0.073, n=51) is closer to significance than before
but still not there on its own.

Reliability is the other place things sharpen: the HC behavioral
`along_var` ICC rises to 0.42 (p=0.006), which now survives a Holm correction
for the five features tested, joining `centroid_green` (ICC=0.71). That
makes two of five click features reliably reproducible in HC, not one.
`orientation_deg` (circular r=0.57, p=0.039) and `centroid_red` (ICC=0.38,
p=0.023) remain significant only narrowly and uncorrected.

New facts about the controls: **MET054 and MET055 are not flagged** by the
FM100 outlier rule. MET051 is now flagged on 3 of 6 features, below the
4-of-6 bar (it was 1 of 6 after MET053b, and 4 of 6 before that), so only
MET020 and MET050 are excluded; the offset after dropping them is 1.05
(R² 0.49), so "PD = HC + a number" still does not depend on a few unusual
controls. CTR vs PD still loses every feature once corrected for testing six
at once (smallest corrected p is now 0.070, `PES_RG`).

One data caveat (resolved 2026-11-17). The raw `.mat` files give new
sessions the group `UNKNOWN`; `metadata.csv` was set to CTR for MET054b and
MET055 by hand, but MET053b was left `UNKNOWN`, so `ssvepBeh` and
`ssvep_beh_fm100`, which filter on the group per session, counted 17 HC pairs
instead of 18 here. MET053b, MET054b and MET055b are now all CTR in
`metadata.csv`; see the next section for the corrected counts.

## What changed when MET055 added a second session (MET055b)

Re-run on 2026-11-17 after adding the second session of **MET055** (healthy
control): EEG grid, 20 manual presses, FM100 and the blue/red linear test.
No new subject, so every group `n` and every session-1 EEG comparison stays
put. Two-session counts: 25 subjects now have two EEG sessions (19 HC; this
also fixes MET053b, now labelled CTR, so every notebook counts 19),
26 have two FM100 sessions, and 27 HC have two behavioral sessions. Results
that pool a subject's sessions (behavioral shape features, FM100 features)
also move, because MET055's pooled values change. The "before" column is the
state after MET055 session 1 (the section above).

| Result | Before (after MET055) | Now, with MET055b |
|---|---|---|
| EEG, session-1 comparisons (classifier, clusters, HC vs subtypes, PC1) | -- | unchanged |
| EEG, test-retest ICC: `ramp_slope_red` / `gain` / trough `depth` | 0.86 / 0.89 / 0.73 (n=24) | 0.90 / 0.90 / 0.74 (n=25) |
| Behavioral, HC vs PD, mean click location (Hotelling) | p=0.0004 | p=0.0004 |
| Behavioral, HC vs PD, `orientation_deg` / `along_var` / `perp_var` (uncorrected) | p=0.019 / p=0.043 / p=0.047 | p=0.009 / p=0.047 / **p=0.062** |
| Behavioral, PD vs HC within-session scatter (Mann-Whitney) | p=0.043 (552 vs 325) | p=0.047 (552 vs 325) |
| Behavioral, HC session-to-session ICC: `centroid_green` / `along_var` | 0.71 (p=0.00001) / 0.42 (p=0.006), n=26 | 0.71 (p=0.00001) / **0.36 (p=0.024)**, n=27 |
| Behavioral, HC session-to-session `centroid_red` ICC / `orientation_deg` circ r | 0.38 (p=0.023) / 0.57 (p=0.039) | 0.33 (p=0.042) / 0.56 (p=0.032) |
| FM100, test-retest `VKS_Angle` circular r | 0.39 (p=0.10, n=25) | 0.33 (p=0.15, n=26) |
| FM100, HC vs PD offset (95% CI, p, R²) | 0.96 ([0.19, 1.77], p=0.008, 0.53) | 0.96 ([0.19, 1.77], p=0.008, 0.53) |
| FM100, offset after dropping flagged controls (R²) | 1.05 (0.49) | 1.05 (0.48) |
| FM100 vs behavioral, severity (pooled) | r=0.72, p=0.0002 (n=55) | r=0.71, p=0.0002 (n=55) |
| FM100 vs behavioral, type/axis (pooled) | r=0.38, p=0.0047 (n=55) | r=0.40, p=0.0029 (n=55) |
| FM100 vs EEG, severity (pooled) | r=0.44, p=0.056 (n=52) | r=0.45, p=0.052 (n=52) |
| FM100 vs EEG, type/axis (pooled) | r=-0.28, p=0.0505 (n=52) | **r=-0.31, p=0.034 (n=52)** |
| EEG test-retest, `ramp_magnitude` ICC / `ramp_angle_deg` circ r | 0.72 / 0.67 (n=24) | 0.72 / 0.64 (n=25) |
| EEG test-retest within HC, `ramp_magnitude` ICC / `ramp_angle_deg` circ r | 0.65 / 0.57 (p=0.059, n=17) | 0.65 / **0.58 (p=0.037, n=19)** |
| Clicks vs EEG, type/axis (pooled) | r=-0.25, p=0.073 (n=51) | r=-0.23, p=0.10 (n=51) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0008 | p=0.0006 |
| Clicks vs EEG individual-differences pairs (25 tests, FDR), pooled | `orientation_deg` vs `ramp_slope_red` survives (r=0.44, corrected p=0.035) | **none survives** (best corrected p=0.134; that pair r=0.34) |

**A repeat session of one control flips three borderline results.** The
click-vs-EEG pair that survived FDR correction for the first time last update
no longer does: MET055's session-2 clicks change its pooled click-line
orientation, and that alone drops the pair from r=0.44 to r=0.34 (checked by
removing only MET055's session-2 clicks: the survivor comes back at corrected
p=0.035). The FM100-vs-EEG type/axis relation goes the other way, back under
0.05 (p=0.034), through the same mechanism on the FM100 side. HC vs PD
`perp_var` drifts to p=0.062. The HC behavioral `along_var` ICC drops to 0.36
(p=0.024) and no longer survives Holm, leaving `centroid_green` as the one
clearly reliable click feature. On the EEG side, the extra HC pair raises
`ramp_slope_red`'s ICC to 0.90, level with `gain`. Within HC, the two extra pairs (MET055b, plus
MET053b now counted as CTR) bring the EEG ramp-angle repeatability under 0.05
(circular r=0.58, p=0.037, n=19).

The pattern from the previous section holds and is now sharper: these
borderline results move across 0.05 with a single control's second session,
so none of them should be quoted as established.

Blue/red linear test: MET055b was recorded with 14 blue steps over 0-1700
instead of the planned 0-2210 (setup error), so it is off the common grid
and kept out of that test's main analyses. Details and an assessment of what
is usable from it: `docs/blueRedLinearFindings.md`.

## What changed when MET056 joined

Re-run on 2026-11-18 after adding session 1 of **MET056** (healthy control,
FM100 PES_BY 16): EEG grid, 20 manual presses, FM100 and the blue/red linear
test (first participant on the extended 0-2210 blue grid). One new subject:
HC goes from n=27 to n=28 at EEG/FM100 session 1 and from 29 to 30 for
clicks. No second session, so every test-retest count stays put (25 EEG
pairs, 26 FM100, 27 HC behavioral) and those ICCs move by < 0.01. The
"before" column is the state after MET055b (the section above).

| Result | Before (after MET055b) | Now, with MET056 |
|---|---|---|
| EEG, HC session-1 trough location (red, green) | 2133, 889 | **1778, 889** (two cells tied to 1e-4) |
| EEG, HC vs protan / deutan (ramp_slope_red, Mann-Whitney) | p=0.0049 / p=0.10 | p=0.0068 / p=0.13 |
| EEG, cluster test protan vs HC / deutan vs HC (largest cluster p) | 0.009 / 0.012 | 0.013 / 0.008 |
| EEG, CVD gamut specificity (CTR not at bound) | 0.74 (20/27) | 0.75 (21/28) |
| EEG, PC1 PD vs CTR (Welch) | p=0.71 | p=0.72 |
| Behavioral, HC vs PD, mean click location (Hotelling) | p=0.0004 | p=0.0006 |
| Behavioral, HC vs PD, `orientation_deg` / `along_var` / `perp_var` (uncorrected) | p=0.009 / p=0.047 / p=0.062 | p=0.010 / **p=0.050** / p=0.064 |
| Behavioral, PD vs HC within-session scatter (Mann-Whitney) | p=0.047 (552 vs 325) | **p=0.050** (552 vs 327) |
| FM100, CTR vs PD (5 magnitude features, uncorrected) | p=0.012-0.027 | p=0.010-0.026 |
| FM100, HC vs PD offset (95% CI, p, R²) | 0.96 ([0.19, 1.77], p=0.008, 0.53) | 0.98 ([0.24, 1.71], p=0.013, 0.52) |
| FM100, offset after dropping flagged controls (R²) | 1.05 (0.48) | 1.07 (0.47) |
| FM100 vs behavioral, severity (pooled) | r=0.71, p=0.0002 (n=55) | r=0.71, p=0.0002 (n=56) |
| FM100 vs behavioral, type/axis (pooled) | r=0.40, p=0.0029 (n=55) | r=0.41, p=0.0024 (n=56) |
| FM100 vs EEG, severity (pooled) | r=0.45, p=0.052 (n=52) | r=0.44, p=0.057 (n=53) |
| FM100 vs EEG, type/axis (pooled) | r=-0.31, p=0.034 (n=52) | r=-0.30, p=0.038 (n=53) |
| Clicks vs EEG, type/axis (pooled) | r=-0.23, p=0.10 (n=51) | r=-0.21, p=0.13 (n=52) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0006 | p=0.0004 |
| Clicks vs EEG pairs (25 tests, FDR), pooled | none survives (best corrected p=0.134) | none survives (0.135) |

**A first-session control mostly confirms what was there.** Nothing crosses
0.05 except the two behavioral HC-vs-PD results that have been sitting on the
line for several updates: `along_var` and PD's within-session scatter both
land at p=0.050 (0.0496, technically still under). The HC EEG trough moves
one grid cell down in red, from 2133 to 1778 at the same green: the two cells
were already within 0.002 of each other and are now tied to 1e-4, so this is
a flat-bottomed trough, not a real shift. All within-group results (FM100 vs
behavioral within CVD and protan; FM100 vs EEG within deutan) are unchanged,
since MET056 is a control.

Blue/red linear test: MET056 is the first session on the 14-step 0-2210 grid.
On the common 0-1700 grid it weakens the NF - YF gap relation with PES_BY
(MET056 has a very good PES_BY but almost no NF - YF gap, NF sitting below
its baseline at high blue, as in MET055b) while YF high holds. Details:
`docs/blueRedLinearFindings.md`.

## What changed when MET057 joined

Re-run on 2026-11-19 after adding session 1 of **MET057** (healthy control,
FM100 TES 128 / PES_BY 65): EEG grid, 18 manual presses, FM100 and the
blue/red linear test (second participant on the 0-2210 blue grid). One new
subject: HC goes from n=28 to n=29 at EEG/FM100 session 1 and from 30 to 31
for clicks. No second session, so test-retest counts stay put. The "before"
column is the state after MET056 (the section above).

| Result | Before (after MET056) | Now, with MET057 |
|---|---|---|
| EEG, HC session-1 trough location (red, green) | 1778, 889 | 1778, 889 |
| EEG, HC vs protan / deutan (ramp_slope_red, Mann-Whitney) | p=0.0068 / p=0.13 | p=0.0054 / p=0.11 |
| EEG, cluster test protan vs HC / deutan vs HC (largest cluster p) | 0.013 / 0.008 | 0.015 / 0.018 |
| EEG, CVD gamut specificity (CTR not at bound) | 0.75 (21/28) | 0.76 (22/29) |
| EEG, PC1 PD vs CTR (Welch) | p=0.72 | p=0.71 |
| EEG, protan vs deutan cluster seeds (of 200) | 0 | 0 |
| Behavioral, HC vs PD, mean click location (Hotelling) | p=0.0006 | p=0.0004 |
| Behavioral, HC vs PD, `orientation_deg` / `along_var` / `perp_var` (uncorrected) | p=0.010 / p=0.050 / p=0.064 | p=0.009 / **p=0.052** / p=0.079 |
| Behavioral, PD vs HC within-session scatter (Mann-Whitney) | p=0.050 (552 vs 327) | **p=0.052** (552 vs 329) |
| FM100, CTR vs PD (5 magnitude features, uncorrected) | p=0.010-0.026 | p=0.014-0.031 |
| FM100, HC vs PD offset (95% CI, p, R²) | 0.98 ([0.24, 1.71], p=0.013, 0.52) | 0.95 ([0.20, 1.71], p=0.011, 0.54) |
| FM100, offset after dropping flagged controls (R²) | 1.07 (0.47) | 1.03 (0.50) |
| FM100 vs behavioral, severity (pooled) | r=0.71, p=0.0002 (n=56) | r=0.71, p=0.0002 (n=57) |
| FM100 vs behavioral, type/axis (pooled) | r=0.41, p=0.0024 (n=56) | r=0.41, p=0.0024 (n=57) |
| FM100 vs EEG, severity (pooled) | r=0.44, p=0.057 (n=53) | r=0.44, p=0.056 (n=54) |
| FM100 vs EEG, type/axis (pooled) | r=-0.30, p=0.038 (n=53) | r=-0.29, p=0.039 (n=54) |
| Clicks vs EEG, type/axis (pooled) | r=-0.21, p=0.13 (n=52) | r=-0.21, p=0.11 (n=53) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0004 | p=0.0008 |
| Clicks vs EEG pairs (25 tests, FDR), pooled | none survives (0.135) | none survives (0.119) |

**The two borderline behavioral results tip back over 0.05.** HC vs PD
`along_var` and PD's within-session scatter, both at p=0.050 last update,
are now at p=0.052. MET057's scatter (421) sits above the HC median, so it
narrows the gap a little. As before, these have crossed 0.05 in both
directions with single controls and should not be quoted as established.
Everything else moves within its usual range. MET057 is a control with a
fairly high FM100 score for its group (TES 128); the outlier rule flags it
on 1 of 6 features (`VKS_MajRad`), below the 4-of-6 bar, so the excluded
controls are still MET020 and MET050. On the EEG grid it is not at bound and
its trough is at the HC location (1778, 889).

Blue/red linear test: MET057 is the second session on the 0-2210 grid. YF
high vs PES_BY holds over sessions (+0.58, p=0.037) but not over
participants (p=0.14), and the YF dip at 1360 now has a CI below 0. MET057's
NF is also below baseline at high blue, so all three 14-step sessions share
that pattern; a setup check is the next step. Details:
`docs/blueRedLinearFindings.md`.

## What changed when MET056's second session joined

Re-run on 2026-11-25 after adding session 2 of **MET056** (healthy control,
FM100 TES 24 -> 56, PES_BY 16 -> 22): EEG grid, 20 manual presses, FM100 and
the blue/red linear test (first participant with both sessions on the
0-2210 blue grid). No new subject, so every session-1 result (EEG
comparisons, clusters, classifier, PC1, gamut) is unchanged. Two-session
counts: 26 subjects now have two EEG sessions (20 HC), 27 have two FM100
sessions, and 28 HC have two behavioral sessions. The "before" column is the
state after MET057 (the section above).

| Result | Before (after MET057) | Now, with MET056b |
|---|---|---|
| EEG, session-1 comparisons (clusters, HC vs subtypes, gamut, PC1) | -- | unchanged |
| EEG, HC session-2 trough location (red, green) | 1778, 889 (n=19) | 1778, 667 (n=20) |
| EEG, test-retest ICC: `ramp_slope_red` / `gain` / trough `depth` | 0.90 / 0.90 / 0.74 (n=25) | 0.90 / 0.90 / 0.74 (n=26) |
| EEG test-retest, `ramp_magnitude` ICC / `ramp_angle_deg` circ r | 0.72 / 0.64 (n=25) | 0.74 / 0.63 (n=26) |
| EEG test-retest within HC, `ramp_magnitude` ICC / `ramp_angle_deg` circ r | 0.65 / 0.58 (p=0.037, n=19) | 0.70 / **0.53 (p=0.051, n=20)** |
| Behavioral, HC vs PD, mean click location (Hotelling) | p=0.0004 | p=0.0005 |
| Behavioral, HC vs PD, `orientation_deg` / `along_var` / `perp_var` (uncorrected) | p=0.009 / p=0.052 / p=0.079 | p=0.009 / **p=0.048** / p=0.079 |
| Behavioral, PD vs HC within-session scatter (Mann-Whitney) | p=0.052 (552 vs 329) | **p=0.048** (552 vs 325) |
| Behavioral, HC session-to-session ICC: `centroid_green` / `along_var` | 0.71 / 0.36 (p=0.024), n=27 | 0.70 / 0.34 (p=0.026), n=28 |
| Behavioral, HC session-to-session `centroid_red` ICC / `orientation_deg` circ r | 0.33 (p=0.042) / 0.56 (p=0.032) | 0.35 (p=0.031) / **0.46 (p=0.070)** |
| FM100, test-retest TES ICC / `VKS_Angle` circ r | 0.91 / 0.33 (p=0.15, n=26) | 0.90 / 0.30 (p=0.17, n=27) |
| FM100, CTR vs PD (5 magnitude features, uncorrected) | p=0.014-0.031 | p=0.016-0.031 |
| FM100, HC vs PD offset (95% CI, p, R²) | 0.95 ([0.20, 1.71], p=0.011, 0.54) | 0.94 ([0.19, 1.71], p=0.014, 0.54) |
| FM100, offset after dropping flagged controls (R²) | 1.03 (0.50) | 1.03 (0.50) |
| FM100 vs behavioral, severity (pooled) | r=0.71, p=0.0002 (n=57) | r=0.71, p=0.0002 (n=57) |
| FM100 vs behavioral, type/axis (pooled) | r=0.41, p=0.0024 (n=57) | r=0.40, p=0.0029 (n=57) |
| FM100 vs EEG, severity (pooled) | r=0.44, p=0.056 (n=54) | r=0.44, p=0.053 (n=54) |
| FM100 vs EEG, type/axis (pooled) | r=-0.29, p=0.039 (n=54) | r=-0.30, p=0.034 (n=54) |
| Clicks vs EEG, type/axis (pooled) | r=-0.21, p=0.11 (n=53) | r=-0.22, p=0.11 (n=53) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0008 | p=0.0008 |
| Clicks vs EEG pairs (25 tests, FDR), pooled | none survives (0.119) | none survives (0.117) |

**The two borderline behavioral results tip under 0.05 again.** HC vs PD
`along_var` and PD's within-session scatter go from p=0.052 to p=0.048.
MET056's scatter (293) is below the HC median, so it widens the gap a
little. Same caveat as every update: these have crossed 0.05 in both
directions with single controls.

**Two repeatability results weaken.** The HC behavioral click-line
orientation circ r drops from 0.56 (p=0.032) to 0.46 (p=0.070), and the
within-HC EEG ramp-angle repeatability moves just over 0.05 (0.53,
p=0.051). Magnitude-type measures (EEG `ramp_magnitude`, `gain`,
`ramp_slope_red`; FM100 TES) stay put or rise. Angle measures are the ones
that keep moving with single pairs.

Blue/red linear test: this is the update that changes the most. MET056
session 2 has the highest YF at high blue of all sessions (1.19) despite a
good PES_BY (22), and its NF sits below baseline again. YF high vs PES_BY
goes from +0.58 (p=0.037) to +0.36 (p=0.21) over sessions, so no feature
of this test tracks the FM100 blue-yellow score any more. With MET056 as
the sixth pair, NF ICCs rise (high 0.53 -> 0.77) and YF high falls
(0.58 -> 0.26). All four 14-step sessions have the lowest NF at high blue;
MET056 shows it a week apart, but it remains confounded with the setup
change. Details: `docs/blueRedLinearFindings.md`.

## What changed when MET059 joined

Re-run on 2026-12-03 after adding session 1 of **MET059** (healthy control,
FM100 TES 44 / PES_BY 27): EEG grid, 20 manual presses, FM100 and the
blue/red linear test (third participant on the 0-2210 blue grid). One new
subject: HC goes from n=29 to n=30 at EEG/FM100 session 1 and from 31 to 32
for clicks. No second session, so test-retest counts stay put. The "before"
column is the state after MET056b (the section above).

Data fix: in `participant_beh_record2026.xlsx`, the row for
`beh_presses_MET059_20261203_145819.json` had `SUB_ID` = MET049, so the first
append wrote MET059's 20 clicks as a second "MET049 session 1". Corrected
the cell to MET059, restored `behavioral_table.csv` from its `.bak` and
re-ran `beh/scripts/update_table.py`.

| Result | Before (after MET056b) | Now, with MET059 |
|---|---|---|
| EEG, HC session-1 trough location (red, green) | 1778, 889 | 1778, 889 |
| EEG, HC vs protan / deutan (ramp_slope_red, Mann-Whitney) | p=0.0054 / p=0.11 | p=0.0098 / p=0.15 |
| EEG, cluster test protan vs HC / deutan vs HC (largest cluster p) | 0.015 / 0.018 | 0.011 / 0.012 |
| EEG, CVD gamut specificity (CTR not at bound) | 0.76 (22/29) | 0.77 (23/30) |
| EEG, PC1 PD vs CTR (Welch) | p=0.71 | p=0.71 |
| EEG, protan vs deutan cluster seeds (of 200) | 0 | 0 |
| Behavioral, HC vs PD, mean click location (Hotelling) | p=0.0005 | p=0.0007 |
| Behavioral, HC vs PD, `orientation_deg` / `along_var` / `perp_var` (uncorrected) | p=0.009 / p=0.048 / p=0.079 | p=0.009 / **p=0.051** / p=0.082 |
| Behavioral, PD vs HC within-session scatter (Mann-Whitney) | p=0.048 (552 vs 325) | **p=0.051** (552 vs 327) |
| FM100, CTR vs PD (5 magnitude features, uncorrected) | p=0.016-0.031 | p=0.014-0.029 |
| FM100, HC vs PD offset (95% CI, p, R²) | 0.94 ([0.19, 1.71], p=0.014, 0.54) | 0.95 ([0.25, 1.73], p=0.007, 0.54) |
| FM100, offset after dropping flagged controls (R²) | 1.03 (0.50) | 1.03 (0.51) |
| FM100 vs behavioral, severity (pooled) | r=0.71, p=0.0002 (n=57) | r=0.71, p=0.0002 (n=58) |
| FM100 vs behavioral, type/axis (pooled) | r=0.40, p=0.0029 (n=57) | r=0.41, p=0.0023 (n=58) |
| FM100 vs EEG, severity (pooled) | r=0.44, p=0.053 (n=54) | r=0.43, p=0.062 (n=55) |
| FM100 vs EEG, type/axis (pooled) | r=-0.30, p=0.034 (n=54) | **r=-0.23, p=0.12 (n=55)** |
| Clicks vs EEG, type/axis (pooled) | r=-0.22, p=0.11 (n=53) | r=-0.17, p=0.20 (n=54) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0008 | p=0.0014 |
| Clicks vs EEG pairs (25 tests, FDR), pooled | none survives (0.117) | none survives (0.116) |

**FM100 vs EEG type/axis loses significance (p=0.034 -> 0.12).** MET059's
FM100 errors sit almost entirely in tray 3 (35 of 44), which gives a
tritan-like `VKS_Angle` of -86 deg. The only other control there is MET020
(-87 deg, already a flagged outlier); the rest of the HC are at 31-79 deg.
At TES 44 the ellipse angle rests on few misplaced caps, so the angle is
weakly determined, but it is a real data point (tray 3 errors confirmed
against the paper record, 2026-12-03) and the pooled correlation cannot
absorb it. The outlier rule flags MET059 on `VKS_Angle` only (1 of 6
features), so the trimmed analyses keep it. The three-way concordance holds
(p=0.0014); within deutan the type/axis relation is unchanged (r=0.63,
p=0.028, n=8). The FM100-vs-behavioral type/axis result, the headline,
gets slightly stronger.

**The two borderline behavioral results tip back over 0.05.** HC vs PD
`along_var` and PD's within-session scatter go from p=0.048 to p=0.051.
MET059's scatter (467) is above the HC median. Same caveat as every update.

Blue/red linear test: MET059 is the first 14-step session whose NF is not
below baseline at high blue (NF high 1.02; the other four 14-step sessions
0.77-0.84). This weakens the setup-artifact explanation for that pattern.
NF and YF overlap for MET059 (gap ~0) despite a good PES_BY (27), so the
FM100 relations weaken further (YF high vs PES_BY +0.28, p=0.32), and the
YF dip at 1360 CI now reaches 0. Details: `docs/blueRedLinearFindings.md`.

## What changed when MET058 joined

Re-run on 2026-12-10 after adding session 1 of **MET058** (healthy control,
FM100 TES 100 / PES_BY 55): EEG grid, 20 manual presses, FM100 and the
blue/red linear test (fourth participant on the 0-2210 blue grid). One new
subject: HC goes from n=30 to n=31 at EEG/FM100 session 1 and from 32 to 33
for clicks. No second session, so test-retest counts stay put. The "before"
column is the state after MET059 (the section above).

MET058 is an unremarkable control everywhere except the blue/red test: FM100
`VKS_Angle` 63 deg (inside the HC range, no outlier flag), within-session
click scatter 324 (the HC median is 325), EEG trough at red 1778 / green 667
with a valid surface fit.

| Result | Before (after MET059) | Now, with MET058 |
|---|---|---|
| EEG, HC session-1 trough location (red, green) | 1778, 889 | 1778, 889 |
| EEG, HC vs protan / deutan (ramp_slope_red, Mann-Whitney) | p=0.0098 / p=0.15 | p=0.0079 / p=0.12 |
| EEG, cluster test protan vs HC / deutan vs HC (largest cluster p) | 0.011 / 0.012 | 0.013 / 0.007 |
| EEG, CVD gamut specificity (CTR not at bound) | 0.77 (23/30) | 0.77 (24/31) |
| EEG, PC1 PD vs CTR (Welch) | p=0.71 | p=0.76 |
| EEG, protan vs deutan cluster seeds (of 200) | 0 | 0 |
| Behavioral, HC vs PD, mean click location (Hotelling) | p=0.0007 | p=0.0006 |
| Behavioral, HC vs PD, `orientation_deg` / `along_var` / `perp_var` (uncorrected) | p=0.009 / p=0.051 / p=0.082 | p=0.008 / **p=0.049** / p=0.084 |
| Behavioral, PD vs HC within-session scatter (Mann-Whitney) | p=0.051 (552 vs 327) | **p=0.049** (552 vs 325) |
| FM100, CTR vs PD (5 magnitude features, uncorrected) | p=0.014-0.029 | p=0.017-0.035 |
| FM100, HC vs PD offset (95% CI, p, R²) | 0.95 ([0.25, 1.73], p=0.007, 0.54) | 0.94 ([0.15, 1.65], p=0.015, 0.56) |
| FM100, offset after dropping flagged controls (R²) | 1.03 (0.51) | 1.01 (0.52) |
| FM100 vs behavioral, severity (pooled) | r=0.71, p=0.0002 (n=58) | r=0.71, p=0.0002 (n=59) |
| FM100 vs behavioral, type/axis (pooled) | r=0.41, p=0.0023 (n=58) | r=0.41, p=0.0023 (n=59) |
| FM100 vs EEG, severity (pooled) | r=0.43, p=0.062 (n=55) | r=0.42, p=0.055 (n=56) |
| FM100 vs EEG, type/axis (pooled) | r=-0.23, p=0.12 (n=55) | r=-0.24, p=0.095 (n=56) |
| Clicks vs EEG, type/axis (pooled) | r=-0.17, p=0.20 (n=54) | r=-0.17, p=0.19 (n=55) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0014 | p=0.0016 |
| Clicks vs EEG pairs (25 tests, FDR), pooled | none survives (0.116) | none survives (0.100) |

**The two borderline behavioral results tip back under 0.05.** HC vs PD
`along_var` and PD's within-session scatter go from p=0.051 to p=0.049.
MET058 sits right at the HC median, so this is the usual one-control
wobble, not new information.

FM100 vs EEG type/axis moves toward significance (p=0.12 -> 0.095) but stays
above 0.05; MET058's ordinary angle dilutes MET059's tritan-like point a
little. The FM100 HC vs PD offset loosens (p=0.007 -> 0.015) but holds.
The FM100 outlier rule now flags MET051 on one feature instead of two (the
fences moved with the new control); the trimmed analysis still drops MET020
and MET050.

Blue/red linear test: MET058's NF is below baseline at every step (high
0.81), so five of six 14-step sessions now show the low NF at high blue;
MET059 is the only exception. MET058's NF is low everywhere, not only at high
blue, so it does not settle the setup-change question. FM100 relations stay
null (YF high vs PES_BY +0.26, p=0.32); the YF dip at 1360 CI is just below
0 again ([-0.13, -0.00]). Details: `docs/blueRedLinearFindings.md`.

## What changed when MET059's second session joined

Re-run on 2026-12-11 after adding session 2 of **MET059** (healthy control,
FM100 TES 44 -> 24, PES_BY 27 -> 12): EEG grid, 20 manual presses, FM100 and
the blue/red linear test (second participant with both sessions on the
0-2210 blue grid). No new subject, so every session-1 result (EEG
comparisons, clusters, gamut, PC1, HC vs PD shape features and scatter) is
unchanged. Two-session counts: 27 subjects now have two EEG sessions (21
HC), 28 have two FM100 sessions, and 29 HC have two behavioral sessions. The
"before" column is the state after MET058 (the section above).

MET059's tritan-like FM100 angle did not repeat: `VKS_Angle` goes from -86
deg (session 1) to +51 deg (session 2, ordinary for a control). MET059 is no
longer flagged as a FM100 outlier on `VKS_Angle`. Its EEG trough also moved
(red 1778 / green 889 -> 1422 / 1333).

| Result | Before (after MET058) | Now, with MET059b |
|---|---|---|
| EEG, session-1 comparisons (clusters, HC vs subtypes, gamut, PC1) | -- | unchanged |
| EEG, HC session-2 trough location (red, green) | 1778, 667 (n=20) | 1778, 667 (n=21) |
| EEG, test-retest ICC: `ramp_slope_red` / `gain` / trough `depth` | 0.90 / 0.89 / 0.74 (n=26) | 0.89 / 0.89 / 0.75 (n=27) |
| EEG test-retest, `ramp_magnitude` ICC / `ramp_angle_deg` circ r | 0.74 / 0.63 (n=26) | 0.74 / 0.64 (n=27) |
| EEG test-retest within HC, `ramp_magnitude` ICC / `ramp_angle_deg` circ r | 0.70 / 0.53 (p=0.051, n=20) | 0.70 / **0.55 (p=0.046, n=21)** |
| Behavioral, HC vs PD, mean click location (Hotelling) | p=0.0006 | p=0.0005 |
| Behavioral, HC session-to-session ICC: `centroid_green` / `along_var` | 0.70 / 0.34 (p=0.026), n=28 | 0.71 / 0.34 (p=0.023), n=29 |
| Behavioral, HC session-to-session `centroid_red` ICC / `orientation_deg` circ r | 0.35 (p=0.031) / 0.46 (p=0.070) | 0.35 (p=0.029) / 0.47 (p=0.059) |
| FM100, test-retest TES ICC / `VKS_Angle` circ r | 0.90 / 0.30 (p=0.17, n=27) | 0.90 / 0.25 (p=0.22, n=28) |
| FM100, CTR vs PD (5 magnitude features, uncorrected) | p=0.017-0.035 | p=0.017-0.035 |
| FM100, HC vs PD offset (95% CI, p, R²) | 0.94 ([0.15, 1.65], p=0.015, 0.56) | 0.94 ([0.16, 1.65], p=0.013, 0.55) |
| FM100, offset after dropping flagged controls (R²) | 1.01 (0.52) | 1.02 (0.52) |
| FM100 vs behavioral, severity (pooled) | r=0.71, p=0.0002 (n=59) | r=0.71, p=0.0002 (n=59) |
| FM100 vs behavioral, type/axis (pooled) | r=0.41, p=0.0023 (n=59) | r=0.41, p=0.0023 (n=59) |
| FM100 vs EEG, severity (pooled) | r=0.42, p=0.055 (n=56) | r=0.42, p=0.058 (n=56) |
| FM100 vs EEG, type/axis (pooled) | r=-0.24, p=0.095 (n=56) | r=-0.26, p=0.063 (n=56) |
| Clicks vs EEG, type/axis (pooled) | r=-0.17, p=0.19 (n=55) | r=-0.17, p=0.19 (n=55) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0016 | p=0.0012 |
| Clicks vs EEG pairs (25 tests, FDR), pooled | none survives (0.100) | none survives (0.106) |

**MET059's tritan-like FM100 point was a one-session result.** Averaged
over both sessions, its angle is ordinary, so FM100 vs EEG type/axis
recovers part of what MET059 session 1 took away (p=0.12 -> 0.095 -> 0.063),
still above 0.05. The FM100 `VKS_Angle` test-retest circ r drops (0.30 ->
0.25) for the same reason.

**Within-HC EEG ramp-angle repeatability is back under 0.05** (circ r 0.55,
p=0.046; it was 0.58 / p=0.037 before MET056b, 0.53 / p=0.051 since). Same
caveat as every angle measure here: single pairs move it across the line.

Blue/red linear test: MET059's NF, flat at baseline in session 1 (high
1.02), is below baseline at every step in session 2 (0.76-0.90, high 0.81).
That makes six of seven 14-step sessions with the low NF at high blue, and
the one exception now has a low-NF session on the same setup. MET059 being
the seventh pair lowers most NF ICCs (high 0.77 -> 0.62). The YF dip at 1360
CI now excludes 0 ([-0.135, -0.018]). FM100 relations stay null (YF high vs
PES_BY +0.22, p=0.41). Details: `docs/blueRedLinearFindings.md`.

## What changed when MET058's second session joined

Re-run on 2026-12-15 after adding session 2 of **MET058** (healthy control,
FM100 TES 100 -> 128, PES_BY 55 -> 92): EEG grid, 20 manual presses, FM100
and the blue/red linear test (third participant with both sessions on the
0-2210 blue grid). No new subject, so every session-1 result (EEG
comparisons, clusters, gamut, PC1) is unchanged. Two-session counts: 28
subjects now have two EEG sessions (22 HC), 29 have two FM100 sessions, and
30 HC have two behavioral sessions. The "before" column is the state after
MET059b (the section above).

MET058 scored worse on the FM100 the second time, all of it on the blue-yellow
axis (PES_BY 55 -> 92, PES_RG 45 -> 36); its `VKS_Angle` barely moved (63 -> 70 deg) and it is
not flagged as an outlier. Its EEG trough moved (red 1778 / green 667 ->
2489 / 1333).

| Result | Before (after MET059b) | Now, with MET058b |
|---|---|---|
| EEG, session-1 comparisons (clusters, HC vs subtypes, gamut, PC1) | -- | unchanged |
| EEG, HC session-2 trough location (red, green) | 1778, 667 (n=21) | 1778, 667 (n=22) |
| EEG, test-retest ICC: `ramp_slope_red` / `gain` / trough `depth` | 0.89 / 0.89 / 0.75 (n=27) | 0.89 / 0.89 / 0.75 (n=28) |
| EEG, test-retest ICC: fitted trough `green` | 0.51 (n=17) | 0.74 (n=18) |
| EEG test-retest, `ramp_magnitude` ICC / `ramp_angle_deg` circ r | 0.74 / 0.64 (n=27) | 0.74 / 0.68 (n=28) |
| EEG test-retest within HC, `ramp_magnitude` ICC / `ramp_angle_deg` circ r | 0.70 / 0.55 (p=0.046, n=21) | 0.69 / 0.62 (p=0.017, n=22) |
| Behavioral, HC vs PD, mean click location (Hotelling) | p=0.0005 | p=0.0005 |
| Behavioral, HC vs PD, `orientation_deg` / `along_var` / `perp_var` (uncorrected) | p=0.008 / p=0.049 / p=0.084 | p=0.016 / p=0.049 / p=0.084 |
| Behavioral, HC session-to-session ICC: `centroid_green` / `along_var` | 0.71 / 0.34 (p=0.023), n=29 | 0.71 / 0.34 (p=0.023), n=30 |
| Behavioral, HC session-to-session `centroid_red` ICC / `orientation_deg` circ r | 0.35 (p=0.029) / 0.47 (p=0.059) | 0.38 (p=0.016) / **0.47 (p=0.048)** |
| FM100, test-retest TES ICC / `VKS_Angle` circ r | 0.90 / 0.25 (p=0.22, n=28) | 0.90 / 0.26 (p=0.19, n=29) |
| FM100, CTR vs PD (5 magnitude features, uncorrected) | p=0.017-0.035 | p=0.017-0.035 |
| FM100, HC vs PD offset (95% CI, p, R²) | 0.94 ([0.16, 1.65], p=0.013, 0.55) | 0.93 ([0.15, 1.65], p=0.015, 0.56) |
| FM100, offset after dropping flagged controls (R²) | 1.02 (0.52) | 1.01 (0.52) |
| FM100 vs behavioral, severity (pooled) | r=0.71, p=0.0002 (n=59) | r=0.71, p=0.0002 (n=59) |
| FM100 vs behavioral, type/axis (pooled) | r=0.41, p=0.0023 (n=59) | r=0.40, p=0.0028 (n=59) |
| FM100 vs EEG, severity (pooled) | r=0.42, p=0.058 (n=56) | r=0.42, p=0.054 (n=56) |
| FM100 vs EEG, type/axis (pooled) | r=-0.26, p=0.063 (n=56) | r=-0.27, p=0.060 (n=56) |
| Clicks vs EEG, type/axis (pooled) | r=-0.17, p=0.19 (n=55) | r=-0.16, p=0.22 (n=55) |
| Three-way joint concordance (FM100, clicks, EEG) | p=0.0012 | p=0.0024 |
| Clicks vs EEG pairs (25 tests, FDR), pooled | none survives (0.106) | none survives (0.189) |

**Most of the behavioral movement is an angle wrap-around, not a change in
MET058's clicks.** MET058's click line is nearly horizontal in both sessions
(7.7 deg in session 1, 175.7 deg in session 2: 12 deg apart on an axial
scale). Pooled over both sessions it sits at 179.9 deg, which on the 0-180
scale lands next to the CVD subjects (133-179) instead of the other controls
(most at 2-33). Linear tests on `orientation_deg` read that as a big jump.
That is what weakens HC vs PD `orientation_deg` (p=0.008 -> 0.016), the
clicks-vs-EEG orientation pairs (orientation vs `ramp_slope_red` r=0.37 ->
0.27, which drops the best FDR-corrected p from 0.106 to 0.189), the
FM100-vs-clicks type/axis r (0.41 -> 0.40) and the three-way concordance
(p=0.0012 -> 0.0024). The circular statistics used for session-to-session
orientation are not affected (circ r 0.47, now p=0.048). Lead: the linear
orientation tests should probably use an axial/circular version, or a
representation that does not wrap at 0/180 for horizontal lines.

**Within-HC EEG ramp-angle repeatability strengthens** (circ r 0.55 ->
0.62, p=0.046 -> 0.017); the fitted trough green coordinate is now
moderately repeatable (ICC 0.51 -> 0.74, n=18).

Blue/red linear test: MET058 reverses MET059's pattern. Session 1 had NF
below baseline at every step (high 0.81); session 2 has NF at or above
baseline at every step (0.97-1.30, high 1.06) and YF below it (0.63-0.90),
so the NF - YF gap goes from negative to clearly positive (high -0.11 ->
+0.27, the largest change of any pair). The NF baseline was low in both
sessions (median 0.95 / 0.91), so the low-NF session is not explained by
the baseline. Six of eight 14-step sessions now show the low NF at high
blue; the two participants with two 14-step sessions besides MET056 show it
in one session only. MET058 as the eighth pair drops every NF ICC (high
0.62 -> 0.39, mean 0.46 -> 0.07) and the gap ICCs (high 0.39 -> 0.17); YF
low stays the most repeatable feature (0.80). FM100 relations stay null
(YF high vs PES_BY +0.14, p=0.59). Details: `docs/blueRedLinearFindings.md`.

## The shape of the project

Several ways of looking at the same underlying question -- does someone
have a color vision deficiency, and if so, which kind and how severe:

1. **`standardizedScores/FM100/`** -- the Farnsworth-Munsell 100 Hue test, a
   validated clinical reference standard, independent of our own stimulator.
2. **`beh/`** -- our stimulator's behavioral (manual match) task: participants
   click the (red, green) mix that looks the same as a fixed yellow.
3. **`ssveps/`** -- our stimulator's EEG task: the same physical judgment,
   measured indirectly via brain response across a 10x10 grid of red/green
   combinations.
4. **`ssvepBeh/`** -- do (2) and (3) actually agree with each other?
5. **`ssvep_beh_fm100/`** -- does (1) encode a continuous severity spectrum
   that (2) (and eventually (3)) also picks up on?

Below, one section per piece, roughly in the order we built them.

## 1. FM100: does our data even make sense against a known clinical test?

`standardizedScores/FM100/notebooks/01_explore.ipynb`

We took the classic 85-cap hue-ordering test, rebuilt its scoring math from
a template we'd used before, and -- before trusting a single number out of
it -- checked our new code against the original template's output on all 69
real test sessions we had at the time (MET048's session came later and has no
template output to check against). **Every score matched bit-for-bit.** That's the kind of
boring-but-essential check that makes everything downstream trustworthy.

With that settled, the scores tell a clean, expected story: protan and
deutan participants both show the classic signature of a red-green
deficiency (their error concentrates on the red-green axis of the test, not
the blue-yellow axis). Two participants stood out as genuinely interesting
edge cases rather than noise:

- **MET047** (one session; no behavioral data) has a total error score about
  as high as our CVD group's average -- but unlike protan/deutan, their errors
  are *evenly* split between the red-green and blue-yellow axes. That's not
  the usual pattern, which is why they were flagged as worth a closer look for
  a different kind of deficiency. In the end their data were too odd to place
  in any group, so they stay `UNKNOWN` and out of every group comparison.
- **MET021**, currently labeled a healthy control from the SSVEP side,
  scores noticeably worse than the control average on this independent
  test -- a hint your instinct about them was onto something, even before we
  touch the other two datasets.

![Mean FM100 error profile, +/-1 SD, for HC, protan, deutan, and the two flagged subjects](figures/findings_fm100_groups_radial.png)

*Protan and deutan both balloon out along roughly the same axis (the classic
red-green pattern), well past HC's tight center; deutan's band is the widest
of the four, the FM100 side of the same "deutan is the least
internally-consistent group" story section 2 tells. The flagged pair
(MET047 + MET021) sits between them and HC -- consistent with an elevated
but non-red-green-specific error, exactly why they were flagged as
different-deficiency candidates rather than folded into CVD.*

Three follow-on notebooks firmed this up. `02_group_comparisons.ipynb` ran
the same magnitude/direction features across every group pair: HC vs protan
and HC vs deutan are significant on every magnitude feature (p<0.025, most
p<0.001), and the confusion-ellipse direction (`VKS_Angle`) is significant for protan (p=0.0039) but not deutan (p=0.30, up from 0.10 before MET048 --
deutan's directions are widely scattered) -- an asymmetry that echoes what section 5 finds in the behavioral/EEG type-axis
story. Protan vs deutan comes back with nothing significant on any FM100
feature (smallest p=0.17), the same underpowered story every protan-vs-deutan
comparison in this project tells at n=9 vs 8. `03_flagged_subjects.ipynb` is just MET020/MET047/MET021 side
by side, in both plot styles, for a closer look at the flagged pair.
`04_hc_vs_pd.ipynb` asked a sharper question: is PD's FM100 profile just
HC's, shifted by a constant? Every magnitude feature differs from HC
(TES p=0.022, PES red-green p=0.012, PES blue-yellow p=0.027, both VKS radii p=0.024) but `VKS_Angle` doesn't (p=0.98) -- PD's error is bigger, not
differently-directed, the same magnitude-not-direction pattern
`02_group_comparisons.ipynb` already found. There genuinely is a real,
non-zero offset (c=0.96, 95% CI [0.19, 1.77], p=0.008) -- but it only explains about half of PD's shape (R²=0.53), so "PD = HC + a number" is a
real partial description, not the whole story.

Two more checks (M3) sharpened both of those: correcting the per-feature
comparisons for testing 6 features at once (Holm) is a real, not just
procedural, tightening -- **CTR vs PD loses every feature** (smallest corrected p is 0.070) and protan vs deutan still has nothing, though HC vs protan (6 of 6) and HC vs deutan (5 of 6) both keep their significant rows (11 in all). And the
offset finding survives a direct stress test: only two CTR subjects
(MET020, already flagged elsewhere in this section, and MET050, who joined
later) are outliers on most of the 6 features, and dropping them
barely moves the offset (0.98 to 1.07) or its R² (0.52 to 0.47) -- "PD = HC + a
number" isn't riding on a couple of unusual controls.

## 2. Behavioral: what your own clicks say

`beh/notebooks/01_explore.ipynb`, `02_shape_features.ipynb`, `03_centroids.ipynb`

This is where the story gets exciting. The first pass (M1) just compared
each group's average click location, and every comparison came back
significant -- including protan vs. deutan (p=0.0029), which is a *cleaner*
split than the EEG task manages on its own best measure (p=0.33). That
alone was worth noting: a direct behavioral report of "this looks the same
color to me" turns out to be a sharper instrument than the indirect neural
signal, at least for telling the two CVD subtypes apart.

Then M2 asked a better question: instead of just *where* someone's clicks
center, what does the *shape* of their click cloud look like? We fit a line
through each person's clicks (PCA) and measured three things about it: which
way it points, how far the clicks spread along it, and how tight they are
around it. The orientation of that line turned out to be remarkable:

> **`orientation_deg` separates every single protan participant from every
> single deutan participant, perfectly** (p=0.0001, and the effect size is
> literally the maximum possible -- every protan subject's line points one
> way, every deutan subject's points another). That's the single strongest
> finding of the whole project so far, and it has now survived two real
> stress tests in a row: the new deutan participant (MET048) landed on the
> deutan side, taking the perfect separation from 7-vs-8 to 8-vs-8, and the
> newest protan participant (MET049) landed cleanly on the protan side too,
> taking it to 9-vs-8 (that p-value is the smallest possible for the sample
> size each time).

![Every protan and deutan subject's click-cloud orientation, one point each](figures/findings_beh_orientation_separation.png)

*Every subject reduced to two numbers: which way their click cloud points
(x) and how tightly the clicks hug that line (y). The x-axis alone fully
separates the two colors -- no protan point falls to the left of any deutan
point (the largest deutan orientation is about 159 degrees, the smallest
protan one about 170).*

One thing did shift: with 8 deutan subjects, the second shape feature --
how far clicks spread *along* the line (`along_var`) -- now also separates
protan from deutan (p=0.038 with MET048; it was 0.072 with 7 deutan). Adding
MET049 on the protan side moved it slightly the other way (p=0.046, still
under 0.05 but closer to the line), while `perp_var` still doesn't separate
the groups either way (p=0.67). That p-value is uncorrected across the three
features, so treat it as a hint next to orientation's clean result, not a
second finding.

M3 turned this into pictures: plotting each subject's own centroid, and
each group's centroid with error bars, makes the same story visible at a
glance -- protan and deutan's line orientations sit in two completely
separate, tight clusters, while deutan turns out to be the least
internally-consistent group we have (the subject-to-subject spread of where
its clicks land is about 1.7 to 4 times every other group's, and its spread
in how far clicks stretch along the line is the largest as well).

Three more notebooks tested how far that story holds up.
`04_reliability.ipynb` asked whether it's stable session-to-session (HC and
PD only -- CVD is excluded, most protan/deutan subjects have just one
session). For HC, only partly: of centroid location and the three M2 shape
features, `centroid_green` is clearly reliable (ICC=0.71, p=0.00001, n=27 paired); `along_var` (ICC=0.36, p=0.024; it survived Holm at n=26 but no longer does), `centroid_red` (p=0.042) and `orientation_deg` (p=0.032) clear 0.05 only narrowly and uncorrected, and `perp_var` is not reliable (p=0.15). That
doesn't undercut M2's headline result -- that used clicks pooled across a
subject's sessions, a more forgiving question -- but it's a real caveat
before trusting any single session's numbers on their own. `05_hc_vs_pd.ipynb`
reran the M1 comparison on HC vs PD specifically (Hotelling p=0.0006; `orientation_deg` (p=0.010) and `along_var` (p=0.050) individually significant too, uncorrected; `perp_var` p=0.064) and found something that has been borderline ever since: PD subjects looked significantly less consistent within a single sitting (Mann-Whitney p=0.023 originally) and show ~70% more within-session click scatter than HC (median 552 vs 327). The test drifted to p=0.053 with MET054 and is back at p=0.043 with MET055 and p=0.047 with MET055b and p=0.050 with MET056, p=0.052 with MET057, p=0.048 with MET056b, p=0.051 with MET059 and p=0.049 with MET058 (n=8 vs 33), so it keeps flipping around the 0.05 line with each control added -- whether PD's motor symptoms show up as noisier clicking is suggestive, not confirmed. `06_outlier_rejection.ipynb`
added ellipse-based outlier detection (per-subject and per-group) and ran
it everywhere: flagged fractions come back similar and unremarkable across
every group (10.5%-15.5% of clicks) -- an honest "nothing alarming" result,
not grounds for adding automatic filtering to the pipeline.

## 3. EEG (SSVEP grid): the harder, indirect measure

`ssveps/notebooks/` -- start with `08_cvd_gamut.ipynb`, `09_variance_components.ipynb`,
`10_gain_shape.ipynb`, `11_reliability_outcomes.ipynb`, and `12_pca.ipynb` for the
headline work; `docs/ssvep_summary.md` has the full history including two
real bugs we found and fixed early on (an axis-swap and a permutation
subsampling issue -- worth knowing about if you're ever surprised by an old
number).

The EEG task is where things get harder, because the signal is indirect and
noisier than a button press. What holds up well:

- **CVD vs. healthy controls is a strong, reliable effect.** Whether a
  subject's response "trough" fit runs off the edge of what we sampled
  predicts CVD with 76.5% sensitivity (13 of 17) / 74% specificity (20 of 27), Fisher exact p=0.0017 (it was p=0.0013, with 77% specificity, before MET055 joined, p=0.0008 with 81% before the healthy controls MET050-MET054, 75% and p=0.0010 before MET049, whose
trough also runs off the grid, and 73%/p=0.0019 before MET048).
- **Protan vs. deutan is a stubborn question, and it's still stubborn.** Three
  independent angles on the EEG data -- a shallower response ramp (protan's
  is shallower, p=0.33), a residual pattern right at the trough after
  removing overall response strength (protan lower than deutan), and the
  first principal component of the whole grid (p=0.61) -- still point the
  same direction they did before, but none reaches statistical significance
  at n=9 vs 8, and both quoted numbers are about where they were after MET048
  (PC1 was p=0.092 back at n=7, the closest of the three then). This is
  consistent with, and motivated, the reliability work below.
- **Reliability matters, and it changed our recommendations.** When we
  checked which EEG measures are actually consistent test-to-retest, the
  ramp slope and overall gain of a subject's response turned out to be
  *more* trustworthy (ICC 0.86-0.89) than the measure we'd started with,
  trough depth (0.73) -- and one early candidate measure was so unreliable
  (ICC 0.20) it's not usable at all. Good news buried in this: this is
  exactly the kind of check that keeps us from building a clinical claim on
  a number that just happens to be noisy.

![HC, protan, and deutan mean SSVEP response grids, percent change from baseline](figures/findings_ssveps_gamut_groups.png)

*The same red/green grid as every other figure here, but now the EEG's own
response surface. HC's dip (paler patch) sits centrally, around red ~2100
/ green ~900. Protan's pale band runs right out to the grid's edge instead
of sitting in the middle, and deutan's pale region is more diffuse (spread
across the upper left and along the diagonal) -- the visual version of
"CVD subjects' troughs tend to lie beyond the sampled red range."*

Four more notebooks (`13_hc_vs_pd.ipynb` through `16_grid_shape_features.ipynb`)
pushed further into the CVD subtype question, and one of them is where
MET048 changes the story. `13_hc_vs_pd.ipynb` found HC vs PD not significant
on `ramp_slope_red` (p=1.0, n=27 vs 6) -- consistent with PD being underpowered
everywhere else in this project. `14_hc_vs_subtypes.ipynb` ran the same
measure three ways: HC vs protan is significant (p=0.0049), HC vs deutan no longer is (p=0.10; it was p=0.064 before MET055 and p=0.041 before MET050-MET054 joined), and
protan vs deutan still isn't (p=0.48) -- matching M6's
Mann-Whitney number above exactly.

Then `15_permutation_stability.ipynb` reran protan vs deutan 200 times at
independent seeds, using the cluster-based permutation test instead of a
whole-grid scalar summary. With deutan at n=7, that test had found a
corrected-significant cluster in 173-196 of 200 seeds (86.5%-98%) -- a
spatially localized difference in the low-red/high-green corner of the grid,
protan higher than deutan -- and the previous version of this document called
it the most solid subtype signal in the SSVEP data. **With MET048 in, the
same test finds a corrected-significant cluster in 0 of 200 seeds, for all
three test variants.** The leave-one-out check in the section above shows it
is this one participant and not a general loss of power: MET048 responds in
exactly that corner (0.8) as strongly as the strongest protan subjects, versus
0.1-0.3 for the other deutan subjects, so the protan-minus-deutan difference
there mostly vanishes. What we can honestly say now: the localized
protan/deutan EEG difference was statistically significant for those 15
subjects but fragile (its seed-0 p-value was 0.046, just under the line), and
it does not hold at n=8 vs 8, nor at n=9 vs 8 now that MET049 (protan) has joined, nor after any of the healthy-control additions since -- still 0 of 200 seeds. It goes back to being a lead, not a finding.
The one comparison in this neighborhood that stays solid is deutan vs HC
(`05_permutation_testing.ipynb`): a cluster survives (p=0.012, 20 grid cells, plus a second 14-cell cluster at p=0.015; it was 22 cells at p=0.013 before MET055, 26 cells at p=0.007 before MET050-MET054, and 55 at p=0.002 before MET048). Protan vs HC has clusters too (19 cells, p=0.009).

Last, `16_grid_shape_features.ipynb` tried a new rotated (tilted) dip model
on top of this, but too few subjects have a valid fit to run the
protan/deutan comparison yet (22% and 38% valid fits, vs 88-100% for HC/PD)
-- the model itself works, the data just isn't there yet.

## 4. Does the EEG test actually agree with what people click?

`ssvepBeh/notebooks/01_explore.ipynb`, then `02_reliability.ipynb`

This is the newest and most carefully-checked piece, because it's the one
that would actually justify using the EEG test clinically. We asked two
different questions, and got two different answers -- which is itself the
finding worth remembering.

**Do clicks land where the EEG response is lowest?** Yes, robustly. We ran
two independently-built statistical tests (deliberately different from each
other, so agreement between them means something), and **every group --
including healthy controls -- shows clicks concentrating significantly
where the EEG signal is weakest.** That's a genuinely nice result: it means
the "metamer" concept the whole stimulator is built around shows up in the
brain data even for people with no diagnosed deficiency, which is exactly
the kind of subtle trend you were hoping to find a hint of. We double-checked
this holds up across repeat EEG sessions too, and it does -- the numbers
from session 1 and session 2 are nearly identical. `04_permutation_stability.ipynb`
pushed that stability check further, rerunning the same test 200 times at
independent seeds for HC, PD, protan, and deutan: **every group stays
significant at every single seed** -- robust to the permutation RNG, not
just to which session you check. `03_clicks_on_grid.ipynb` is the picture
that makes this finding visible at a glance -- the EEG grid as a heatmap
with each participant's actual clicks scattered on top, per subject and
per group, with and without `beh/`'s M4 outlier filter. And
`05_toroidal_shift_explained.ipynb` is a from-scratch, step-by-step
walkthrough of the toroidal-shift null model itself (a synthetic 5x5 grid,
then a real subject) for anyone who wants to understand the test, not just
its output.

![CVD group: EEG response grid next to behavioral click density, same axes](figures/findings_beh_eeg_overlap_cvd.png)

*The CVD group's version of `docs/experiment_summary.md`'s HC figure --
clicks (right) concentrate along the same diagonal band where the EEG
response (left) is weakest, the pattern the spatial-overlap tests confirm
statistically in every group, not just this one.*

**Does a person's EEG-measured severity track their behavioral severity?**
Here's the honest part: at first glance, yes -- your click-line orientation
(the same measure that perfectly splits protan/deutan) correlated with the
EEG's most reliable measures. But when we corrected for the fact that we'd
tested 25 different feature pairs at once, and when we checked whether the
relationship holds up across repeat EEG sessions, **it didn't survive either check**. After MET055's first session one pair, click-line orientation vs the EEG ramp slope, briefly cleared the correction for 25 tests (r=0.44, corrected p=0.035); MET055's second session changed that subject's pooled click orientation and the pair fell back (r=0.34, corrected p=0.134), so nothing survives now. The repeat-session check comes out the same way: among the 25 subjects with two EEG sessions, the strongest session-1 pairs do not replicate at session 2 (for example `beh_red` vs `eeg_red`, p=0.009 at session 1 and p=0.56 at session 2). We wrote up why this correlation has been so hard to pin down (see `docs/ssvepbeh_reliability_gaps.md`): testing 25 separate pairs instead of the joint pattern likely dilutes the signal, and -- this is the sharper point -- **we currently have zero participants with deutan who've done the EEG task twice**, so we can't even check reliability for the comparison that matters most. That document lays out concrete next
steps (a smarter multivariate test, and how much more repeat-session CVD
data would actually help). MET048 (one session, like every deutan participant
so far) doesn't change that: zero deutan participants have a repeat EEG
session. It also illustrates why the multiple-testing caution matters -- the
strongest-looking click-vs-EEG pair within deutan alone changed from
`beh_red` vs `eeg_green` (r=-0.92, n=7) to a different pair, `beh_red` vs
`eeg_red` (r=0.83, n=8), the moment one participant was added.

## 5. FM100 vs. behavioral and EEG: chasing the continuous severity spectrum

`ssvep_beh_fm100/notebooks/01_fm100_reliability.ipynb`, then `02_fm100_vs_behavioral.ipynb`

This is the project born directly from your own hunch: that FM100's score
isn't just "protan or deutan or neither," but might carry a continuous
severity signal the categorical labels throw away -- and that this signal
should show up in the behavioral data too. We learned from `ssvepBeh/`'s
mistake and built this one differently from the start: instead of testing
every FM100 feature against every behavioral feature (the approach that
diluted itself last time), we picked exactly two pre-specified questions
going in -- does overall error *magnitude* line up (severity), and does
error *direction* line up (type/axis) -- and checked FM100's own test-retest
consistency before leaning on either.

**FM100's severity features are trustworthy; its direction feature is
shakier.** Total error and the confusion-ellipse's size are highly
consistent session-to-session. Which *way* that ellipse points is not
(circular r=0.39, p=0.10, not significant) -- worth knowing going in, not discovering after the
fact.

**Severity: a strong signal, but likely a between-group one for now.**
Pooled across everyone (n=56), FM100 error magnitude and your behavioral spread line up strongly (r=0.71, p=0.0002 -- about as strong a relationship
as this project has found anywhere). But split apart by group, that relationship doesn't hold up on
its own within HC, CVD, PD or deutan at our current sample sizes (protan
alone reaches p=0.037 on 9 subjects, one uncorrected test of six) -- most likely
because it's substantially "sicker people score worse on both tests,"
which we already knew, rather than a fine-grained continuum. Not
disproven, just not yet confirmed -- worth revisiting once we have more
participants per group.

**Type/axis: the more exciting result.** FM100's confusion-ellipse
direction and your click-line orientation line up significantly overall
(r=0.41, p=0.0024, n=56), *and* that relationship holds up within the CVD
group on its own (r=0.54, p=0.031, n=17) -- not
just because CVD and healthy participants differ, but because CVD
participants who differ from each other in one measure tend to differ from
each other the same way in the other. That's a genuinely more convincing
kind of evidence for a real, continuous, shared signal, even though it's
riding on FM100's noisier direction feature.

### Then we extended the same two questions to the EEG data

`ssvep_beh_fm100/notebooks/03_eeg_reliability.ipynb`, then `04_fm100_vs_eeg.ipynb`

Same two pre-specified tests, same reused code, now against the EEG
measures (steepness and direction of how the brain response ramps with
red/green) instead of your clicks. **Both EEG results echo the behavioral
ones, just weaker** -- which is itself a consistent, sensible pattern: EEG
has been the noisier, more indirect measure everywhere else in this
project too.

- **Severity** points the same way overall (r=0.42, n=56) but is no longer significant (p=0.054; it was r=0.48, p=0.026 before MET054's second session and MET055 joined), is much weaker than with behavioral data, and (same as before) doesn't hold up within any single group at our current sample sizes.
- **Type/axis** is no longer significant overall (r=-0.27, p=0.060, n=56; p=0.026 before MET055, p=0.0505 with MET055's first session only, p=0.034 before MET056, p=0.038-0.039 with MET056 and MET057, p=0.034 with MET056b, p=0.12 with MET059, p=0.095 with MET058, p=0.063 with MET059b). MET059's tritan-like FM100 angle (-86 deg) in session 1 is what moved it; it did not repeat in session 2 (+51 deg), which brought p back to 0.063 (0.060 with MET058b). Within
  groups, only deutan shows a significant relationship (r=0.63, p=0.028,
  n=8) -- it held up when MET048 joined (it was p=0.034 at n=7) and again
  when MET049 (protan) joined, which is encouraging, but at that size it's
  still a lead worth watching, not yet as solid as the behavioral version's
  within-CVD result (n=17).

**Put together, the clearest single result across this entire line of
work is still the behavioral one**: FM100's confusion-ellipse direction
tracking your click-line orientation within the CVD group alone. The EEG
extension confirms the same underlying pattern shows up a second way, just
more faintly -- more evidence for the idea, even if the EEG signal alone
wouldn't have been convincing on its own.

### Then we asked whether all three agree at once, not just two at a time

`ssvep_beh_fm100/notebooks/05_three_way_type_axis.ipynb`

FM100, your clicks, and the EEG each give a "which way does this
deficiency point" reading. We'd tested FM100-vs-clicks and FM100-vs-EEG;
the third pairing -- your clicks directly against the EEG reading, with
FM100 out of the picture -- had never been checked. So we checked it, and
then asked the more interesting question it sets up: do all three agree
*together*, as one combined pattern, even in a case where one of the three
individual pairings comes up empty?

**The third pairing (clicks vs. EEG) doesn't hold up on its own** -- no
real relationship there in isolation (p=0.13, n=52). That could have been a
discouraging result. **But testing all three together anyway, as one combined
question, found a real signal** (p=0.0004) -- FM100, your clicks, and the EEG
do share structure as a group, even though one of the three ways of pairing
them up individually comes up empty. This is honestly the most compelling
piece of evidence in the whole project for your original idea: it's not
resting on one strong measurement that might be a fluke, it's a pattern
that's consistent enough across three completely independent ways of
measuring the same thing that it survives one of them not lining up
directly.

![The three pairwise |circular correlation| values, with the joint concordance statistic marked](figures/findings_three_way_concordance.png)

*FM100-vs-behavioral and FM100-vs-EEG each carry real signal on their own;
behavioral-vs-EEG (right bar) is the weak edge, well below the joint
statistic (dashed line) -- and still doesn't drag the joint test below
significance.*

We also spotted a new, specific lead worth keeping an eye on: within the
protan group alone, that "empty" pairing (clicks vs. EEG) actually *does*
show a significant relationship (r=-0.55, p=0.013, n=9 protan participants --
it held up after MET049 joined; that's still a hint to chase with more data,
not a settled finding yet).

## Where this leaves us

- **Solid and ready to lean on:** behavioral group separation (especially
  click-line orientation for protan/deutan), the CVD-vs-control EEG signal,
  the spatial agreement between clicks and EEG response (now also confirmed
  robust to the permutation seed, not just the session), and FM100's own
  severity features being reliably measured -- plus a real (if partial)
  constant offset between HC's and PD's FM100 profile shape.
- **The protan/deutan EEG split is back to open:** for a while protan and
  deutan's EEG responses looked significantly different in one localized
  region of the grid (a cluster-based test, stable across seeds at n=7 deutan).
  Adding one deutan participant (MET048, a strong EEG responder) erased it --
  0 of 200 seeds -- and dropping only that participant brings it back; adding
  MET049 (protan) afterward left it at 0 of 200 too, so it stays erased.
  Behavior is the reliable place to separate the subtypes (click-line
  orientation, perfectly, now at 9 vs 8); in the EEG, protan vs deutan is
  unresolved at this sample size, and a reminder that a "stable across seeds"
  result can still be one participant away from disappearing.
- **Promising but not yet proven:** whether EEG severity tracks behavioral severity person-by-person (one pooled pair, click-line orientation vs the EEG ramp slope, briefly survived multiple-comparison correction at n=51 and fell back with MET055's second session; none survives at n=52); whether FM100's or the EEG's severity spectrum
  is a true within-group continuum or mostly a between-group difference we already knew about (the pooled FM100-vs-EEG relationships, both severity and type/axis, are now borderline rather than significant); the EEG version of the type/axis result, currently
  only significant within deutan at n=8 (it survived MET048); the
  protan-specific clicks-vs-EEG lead from M3 (n=9, it survived MET049); the
  rotated-dip shape-feature comparison for protan/deutan, blocked on too few
  valid fits (25%/38% valid). All real, honestly-documented open questions,
  not dead ends.
- **The most convincing result across the whole project:** the three-way
  finding -- FM100, your clicks, and the EEG all agree as a group on which
  way a deficiency points, a pattern robust enough to survive one of the
  three individual pairings coming up empty. Direct evidence for your
  "masked continuous spectrum" idea holding up across three independent
  instruments at once, not just one.
- **Not yet started:** everything in this line of work now comes back to
  sample size -- more CVD/protan/deutan participants would let us actually
  test whether the severity spectrum and the three-way agreement hold up
  *within* a single diagnostic group, and would unblock the rotated-fit
  shape comparison above -- the one recurring bottleneck across every
  piece of this project. MET048 is the clearest illustration so far: one
  participant out of 16 protan/deutan subjects was enough to flip a result
  that looked stable. MET049, right after, is the useful counter-example:
  one more participant, this time on the protan side, moved plenty of
  numbers a little but flipped nothing -- a reminder that both things are
  true at this sample size, a single participant can be decisive or can be
  business as usual, and you often can't tell which in advance.
  The six healthy-control sessions added since (MET050-MET054) show the third
  pattern: no single participant mattered, but together they nudged two
  marginal results (HC vs deutan in the EEG, PD's within-session scatter in
  the clicks) back above p=0.05. MET053's second session, a repeat of an
  existing control, did the same to one more (HC vs PD `along_var`, p=0.049
  to 0.053) and otherwise only touched reliability numbers. MET054's second session and MET055 then moved results in both directions at once: PD's within-session scatter and `along_var` came back under 0.05, one click-vs-EEG pair survived correction for the first time, and the FM100-vs-EEG pooled results slipped to p=0.056 and p=0.0505. MET055's second session reversed two of those (the click-vs-EEG survivor is gone, FM100-vs-EEG type/axis is back at p=0.034) -- the clearest sign yet that these borderline results are not stable enough to hang a conclusion on. MET056 (a first-session control) flipped nothing: HC vs PD `along_var` and PD's within-session scatter both sit at p=0.050. MET057 moved them to p=0.052 and MET056's second session back to p=0.048. MET059 moved them to p=0.051 and, with a tritan-like FM100 angle, took the FM100-vs-EEG type/axis result from p=0.034 to p=0.12. MET058 moved the two behavioral results back to p=0.049 and FM100-vs-EEG type/axis to p=0.095. MET059's second session left the session-1 results alone, moved FM100-vs-EEG type/axis to p=0.063 (its tritan-like angle did not repeat) and brought within-HC EEG ramp-angle repeatability back under 0.05 (p=0.046). MET058's second session (a click-line angle that wraps from 8 to 180 deg when pooled) weakened HC vs PD `orientation_deg` to p=0.016 and the three-way concordance to p=0.0024, and strengthened within-HC EEG ramp-angle repeatability (p=0.017).

## Come play

Every number above has a notebook behind it, and every notebook is meant to
be opened, not just read. A few easy ways to push further, if you're in the
mood:

- In any `beh/` or `ssvepBeh/` notebook, swap the `categories`/`sub_ids`
  lists for a different set of participants -- e.g. put MET047 and MET021
  side by side with protan/deutan and see where they fall.
- In `standardizedScores/FM100/notebooks/01_explore.ipynb`, try the
  `window=` smoothing parameter on a few individual participants' error
  profiles and see whose shape changes the most.
- In `ssveps/notebooks/12_pca.ipynb`, the PCA loadings are sitting right
  there as heatmaps -- worth a look even without changing anything.
- In `ssveps/notebooks/15_permutation_stability.ipynb`, add
  `metadata_df = metadata_df[metadata_df.sub_id != 'MET048']` right after
  the data loads and rerun: the old 173-196-of-200 cluster comes back. Then
  try dropping a different deutan subject instead (nothing else brings it
  back) -- a quick way to feel how much one participant can matter at n=8.
- In `beh/notebooks/06_outlier_rejection.ipynb`, try `n_std=1.5` or `2.5`
  instead of the default 2.0 and see how much the flagged fractions move.
- Anywhere you see a `seed=` parameter, changing it re-shuffles the
  permutation test's random draws -- a good way to build intuition for how
  stable a given p-value really is.
- In `ssvep_beh_fm100/notebooks/02_fm100_vs_behavioral.ipynb`,
  `04_fm100_vs_eeg.ipynb`, or `05_three_way_type_axis.ipynb`, the
  `categories` list controls which group breakdowns get tested -- try a
  hand-picked `sub_ids` list (e.g. just protan, or MET047/MET021 again) to
  see if the severity or type/axis relationship looks any different for a
  subset you're curious about.
- `05_three_way_type_axis.ipynb`'s joint test works with any number of
  angle features, not just three -- if you ever add a fourth angle-style
  measurement to this project, `type_axis.joint_concordance_test` is ready
  for it without changes.

Nothing breaks by experimenting -- every notebook reloads its data fresh
from the raw files each time, so there's nothing to accidentally corrupt.
Go see what you find.
