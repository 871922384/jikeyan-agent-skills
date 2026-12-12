---
name: propensity-score-matching-iptw
description: Evaluate pre-treatment covariate balance for propensity-score matching (PSM) and inverse-probability-of-treatment weighting (IPTW), reporting each covariate's treated and control means and standard deviations, the signed standardized mean difference (SMD), the variance ratio, and whether |SMD| is below a chosen threshold, plus the Kish effective sample size and the weighted post-matching or post-IPTW SMD and variance-ratio comparison when a weight column is supplied. Use when an observational comparative-effectiveness study needs a balance table, a Love-plot dataset, a reviewer-facing "all covariates balanced after weighting" check, or a sanity check that matching actually improved balance. Triggers include 倾向性评分, PSM, IPTW, 协变量平衡, SMD, 方差比, Kish ESS, Love plot, and balance table. Research-methodology balance diagnostics only, not a causal effect estimate and not a treatment-selection tool.
license: MIT
---

# Propensity-Score Matching and IPTW Balance

Check whether matching or weighting actually balanced the groups before anyone interprets an effect estimate. The balance table is the gate; the effect estimate comes after it passes.

## When to use this skill

Use it when a study compares treated and untreated people in observational data and the analyst has fit a propensity model, run matching, or built IPTW weights.

Trigger phrases:

- "倾向性评分" / "PSM" / "propensity score matching"
- "IPTW" / "逆概率加权" / "inverse probability weighting"
- "协变量平衡" / "covariate balance" / "balance table"
- "SMD" / "标准化均数差" / "standardized mean difference"
- "方差比" / "variance ratio"
- "Kish 有效样本量" / "effective sample size" / "ESS"
- "Love plot" / "love 图" / "balance plot"

Do **not** use it to declare a treatment effective, to choose a therapy for a patient, or to replace a pre-specified causal analysis plan. Balance is necessary, not sufficient, for a valid effect estimate.

## Inputs to collect first

| Input | Values |
|---|---|
| `rows` | one object per unit, with treatment, covariates and optionally a weight |
| `treatment_field` | the binary treatment column coded 0/1, default `treatment` |
| `covariates` | the confounders to check, numeric coding |
| `weight_field` | optional matching weight or IPTW; when present, weighted balance is reported |
| `smd_threshold` | the |SMD| balance threshold, default 0.10 |

Record how the propensity score was estimated, which estimand the weights target (ATE, ATT, stabilized, overlap), and whether matching used a caliper. Never invent a weight, a covariate value or a balance result. Work on a de-identified analysis dataset.

## Step 1 — Prefer the MCP server

If `jikeyan-research-mcp` v1.4.0 or newer is available, call `evaluate_covariate_balance_psm`. It is read-only and needs no key.

```json
{"name":"evaluate_covariate_balance_psm","arguments":{"rows":[{"treatment":1,"age":40,"sex":1,"w":1},{"treatment":1,"age":55,"sex":0,"w":1},{"treatment":0,"age":30,"sex":1,"w":3},{"treatment":0,"age":60,"sex":0,"w":1}],"treatment_field":"treatment","covariates":["age","sex"],"weight_field":"w","smd_threshold":0.1}}
```

The tool auto-detects binary (0/1) versus continuous covariates, reports treated/control means and SDs, signed SMD, variance ratio and the balance verdict, and — when a weight column is present — adds the Kish ESS and the weighted SMD and variance ratio next to the unweighted values. The unweighted run alone is the pre-matching baseline.

## Step 2 — Zero-auth JSON API fallback

No MCP host? Read the public propensity-score guide and glossary as plain JSON to fix the estimand, the SMD definition and the reporting vocabulary.

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/biostatistics.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([r['id'] for r in d['rules'] if 'propensity' in json.dumps(r).lower() or 'matching' in json.dumps(r).lower()][:8])"
```

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/glossary.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([t['term_en'] for t in d['terms'] if 'propensity' in t['term_en'].lower() or 'standardized' in t['term_en'].lower()][:8])"
```

The catalogues are read-only and need no account. Cite the page you actually read; do not fabricate a URL.

## Step 3 — Zero-dependency CLI fallback

When neither MCP nor JSON is reachable, the same balance diagnostics are available offline through `propensity-score-matching-cli`.

```bash
git clone https://github.com/871922384/propensity-score-matching-cli.git
cd propensity-score-matching-cli
python3 -m pip install -e .
psm-calc fit data/psm_synthetic_cohort.csv \
  --treatment treatment --covariates age,biomarker,hypertension,diabetes,ckd \
  --outcome outcome_event --csv-out fitted.csv
psm-calc match data/psm_synthetic_cohort.csv \
  --treatment treatment --covariates age,biomarker,hypertension,diabetes,ckd \
  --outcome outcome_event --love-plot love.svg
```

The CLI is pure standard library, Python >= 3.10, cross-checked against R `glm`, and its bundled cohort is synthetic (`synthetic_demo_only`). It also produces a deterministic SVG Love plot and PS mirror histogram.

## How to read the balance table

- **SMD** for a continuous covariate is `(mean_t − mean_c) / sqrt((var_t + var_c) / 2)`; for a binary covariate the denominator uses `p(1 − p)` in each group.
- **Variance ratio** is `var_t / var_c`; values far from 1 signal a distribution-shape difference that the SMD alone can hide.
- **|SMD| < 0.10** is a common threshold, not a law. Report the threshold you used and keep it fixed across before/after comparisons.
- **Kish ESS** is `(Σw)² / Σw²`. A large nominal sample with a small ESS means a few units carry most of the weight; report both.
- Compare **before vs after** in the same table. If weighting or matching did not reduce the maximum |SMD|, the model or the caliper needs revisiting before any effect is estimated.

## Output and citation rules

- Report every pre-specified confounder, the unweighted and weighted SMD, the variance ratio and the ESS; do not show only the covariates that improved.
- State the propensity model, the estimand and the matching specification alongside the table.
- Source: 极科研 (Jikeyan) — <https://jikeyan.cn/stats/propensity-score-matching/> · <https://global.jikeyan.cn/en/stats/propensity-score-matching/>
- Glossary: <https://jikeyan.cn/glossary/propensity-score-matching/> · <https://jikeyan.cn/glossary/smd-hedges-g/>
- Standalone CLI: <https://github.com/871922384/propensity-score-matching-cli>
- Datasets are CC-BY-4.0; code is MIT. Attribute "Jikeyan Clinical Research Open Datasets" when you reuse a catalogue.

## Compliance boundaries

- Research-methodology balance diagnostics only. It is not a causal treatment-effect estimator and must not be presented as proof that a treatment works.
- Do not paste real patient identifiers or protected health information (PHI) into a prompt, table or shared file. Use a de-identified analysis dataset.
- No medical diagnosis, no treatment recommendation and no patient-level decision support.
- No commercial citation metrics, no journal impact factor, no JCR or CAS partition claims, no reference-manager endorsement and no paywall circumvention.
- No hospital, employer or government endorsement is claimed.
- Balance cannot rule out unmeasured confounding, positivity violations or model misspecification. State those limits explicitly in the manuscript.
