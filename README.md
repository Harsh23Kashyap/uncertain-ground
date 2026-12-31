# Uncertain Ground

[Study website](https://harsh23kashyap.github.io/uncertain-ground/)

An aggregate reanalysis and decision-accounting desk for **Human Heuristics for AI-Generated Language Are Flawed** (Jakesch, Hancock and Naaman; PNAS 2023). The application makes the trade-off between confidence, coverage and explicit error costs inspectable.

## Findings

The three released main-study files contain **55,450 judgments** after the source `rating_time > 4` filter. The pooled source half-credit calculation is **51.74%**. Forced binary suspicion has **51.87%** accuracy. Keeping definite answers yields **52.51%** accepted accuracy at **31.59%** coverage.

Under the registered illustrative scenario (10% AI prevalence; false-AI cost 5; missed-AI cost 1; deferral penalty 0.10), definite-only has **0.5475** assigned loss per judgment versus **0.1000** for either always-human or defer-all. The primary difference is **+0.4475**, with an approximate crossed-cluster percentile interval **[0.4180, 0.4792]**. Positive means worse. The simple controls remain visible even when the confidence rule loses.

The prevalence and costs are authored assumptions. Historical conditional rates are held fixed when the class mix changes. This does not establish current-model performance, operational review quality, population prevalence or a useful deployment policy.

## What was reproduced and extended

- All 32 paper pages were read in extracted text, including references and supporting information. The complete released README and 326-line R script were read.
- The main-study time filter, half-credit scoring and binary suspicion variable were ported to Python. The R script was not run; regression, text-feature and validation-study analyses are outside this reproduction.
- Six fixed policies are evaluated over 1,512 registered cohort/scenario cells. No policy or threshold was fitted to improve the outcome.
- Two thousand two-way pigeonhole bootstrap replicates per cohort independently resample respondent and profile groups, multiplying their weights per judgment. These are approximate sensitivity intervals conditional on the released convenience cohorts and grouping fields.
- A separate integer/rational checker verifies bins, policy counts and all cost cells. Twenty bootstrap replicates are independently accumulated; all saved percentiles are verified. A supplemental rational audit checks every primary point.

The source accuracy plot gives “not sure” half credit. The source binary suspicion variable groups it with suspected AI. The application keeps these estimands separate. An abstention is never counted as a correct decision; accepted accuracy at zero coverage is undefined.

## Reproduce

Python 3.12+ with NumPy 2.4.4 and Node 24:

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python acquire.py
python verify_release.py
python -m http.server 4652 --directory site
```

Acquisition verifies the hashes of five public OSF source files. A fresh isolated execution must reproduce all three canonical results byte for byte, including all bootstrap draws. Website aggregates must equal the frozen summary, and browser calculations must match all registered accounting cells. A separate rational application check covers all 19,440 supported slider/cost/policy combinations, including prevalence values between registered grid points.

`PROTOCOL.md` and the runner/checker were committed before new outcomes. `FROZEN.json` protects the checked science. `audit_primary.py` is an additional post-run verification, with its timing retained in Git. The slider supports arithmetic what-if values between registered prevalence points; these are not new observations.

## Sources, privacy and attribution

- [Paper, version 4](https://arxiv.org/abs/2206.07271v4).
- [Authors’ data and code](https://osf.io/284yv/).

Credit: Maurice Jakesch, Jeffrey T. Hancock and Mor Naaman. The authors’ repository states that human profile texts were redacted for privacy and legal reasons. No profile-text files were acquired or reconstructed. No raw responses, demographics, explanations, participant/profile IDs or R source are redistributed. Only derived aggregates are included. Node metadata provides no explicit dataset/code license; reproduction fetches public files with hash checks instead of bundling them. This independent extension implies no endorsement.

The site does not assess any person's writing. No new generated text, classifier training, persuasion optimization or human study was performed. No outreach was sent. Manual spoken-reader, OS reduced-motion, 200% zoom and external usability tests are not claimed.
