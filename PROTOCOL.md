# Prospective uncertainty and decision-accounting reanalysis

14 December 2026. Frozen before computing new policy outcomes.

## Source and question

Human Heuristics for AI-Generated Language Are Flawed (Jakesch, Hancock, Naaman; PNAS2023; arXiv2206.07271v4), read in full with supplementary material. Released OSF node284yv, three main-study CSVs and analysis.Rmd. Source README explicitly redacts human-written profile texts for privacy/legal reasons. Do not acquire profile-text files or reconstruct redactions. No new text generation, detector training, persuasion optimization or human evaluation.

Question: what changes when uncertain judgments become a deferral rather than a forced source decision, and do confidence-based decisions beat trivial controls under an explicit cost/prevalence scenario?

## Cohort and source reproduction boundary

Use all three released main studies only (hospitality, dating, professional). Follow the released analysis's rating_time >4seconds filter and its five exact rating strings. Unknown/missing/nonfinite times or labels are reported, not silently recoded. Match source profile_type ai/human. No demographic/explanation/text columns are used or published. Preserve random respondent id and context/profile_id only privately for resampling; namespace both by context. Record rows/unique groups before and after filter. The observed id column repeats12/16ratings per respondent; source role interpretation remains limited to this released long-format grouping.

Port the released accuracy calculation: sign-positive ratings scoreAI, sign-negative scorehuman, Notsure receives0.5accuracy regardless of source. Separately reproduce binary suspicion Notsure-or-AI versus human, corresponding to rating_num<0's complement used in the source regression preparation. Do not call these the same accuracy. Source R code is read, not executed here; no full regression/feature-pipeline reproduction claim. Published rounded main results are contextual comparisons, not a gate that can justify altering inclusion until they match.

## Fixed policies and controls

1. suspicion_binary: classify Notsure and either AI rating as AI, human ratings as human; coverage1.
2. defer_unsure: defer Notsure; otherwise use rating direction.
3. definite_only: accept only DefinitelyAI or Definitelyhuman; defer all others.
4. always_human.
5. always_ai.
6. defer_all.

No threshold is fitted or selected after observing outcomes. Report confusion/deferral counts by true source and context, plus pooled counts. Pooled is observed judgment-weighted convenience mixture, not an equal-context or population estimator. Accepted accuracy is undefined at zero accepted; deferrals are not correct decisions.

## Assumption scenarios and primary comparison

Evaluate prevalence π∈{.01,.05,.10,.25,.50,.75,.90}, false-AI cost F∈{1,5,10}, missed-AI cost1, deferral penalty D∈{.05,.10,.25}. Each policy's expected accounting loss is (1−π)*(F*Pr(AI decision|human)+D*Pr(defer|human)) + π*(Pr(human decision|AI)+D*Pr(defer|AI)). These π/costs are authored assumptions. Historical conditional rates are held fixed; no claim of transport to current models or platforms. Deferral penalty is an abstract assigned loss, not a measured review system, guaranteed perfect review or post-review accuracy.

Primary fixed comparison: pooled definite_only loss minus min(always_human,defer_all) at π=.10,F=5,D=.10. Both trivial controls are present even if the new triage looks worse. Positive difference means definite-only is worse. Report all other policy/scenario outcomes, not just favorable ones. Four cohort views×63scenarios×6policies=1512cells.

## Uncertainty and independent checks

For each context and pooled view, apply2000two-way pigeonhole bootstrap replicates: independently multinomial-resample context-namespaced respondent and profile groups with replacement, multiply their group weights for each observed judgment, then recompute primary difference and original half-credit accuracy. Seed20261214plus deterministic cohort index. Use2.5/97.5percentile intervals. These are approximate crossed-cluster sensitivity intervals conditional on released cohorts, not random-population coverage guarantees or certification of safe deployment. Stop/report if any replicate has a zero truth-class denominator; do not silently replace it.

A separate checker parses raw CSVs with different aggregation logic, exactly checks all truth/rating bins, source half-credit/binary measures, six policy tables and all1512costcells using rational arithmetic. Bootstrap checks cover deterministic rerun, saved replicate ranges and percentile convention; do not claim independent semantic validation of source identifiers. Browser projection must equal saved aggregate outputs; all1512scenario calculations checked against saved values. Fresh run must match canonical result bytes.

## Publication and failure rules

Freeze source hashes and runner before outcomes. Preserve first failures and result hashes; do not tune data filter/policies after results. Publish only derived aggregates, code written for this study and pinned acquisition instructions. No explicit dataset/code license is attached in OSF node metadata; do not bundle its raw CSVs or Rscript. Runtime checks fetch public sources and reject hash drift. No source participant IDs, demographic values, explanations or profile texts in the website/release. No Gmail/contact/outreach. Current role is not recruiting availability. Any future outreach follows the owner's personal review and the faculty page's authorship preference.
