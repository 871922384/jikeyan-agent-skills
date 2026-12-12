---
name: clinical-regression-table2
description: Build a publication-grade clinical Table 2 with multivariable regression and reviewer-ready effect estimates. Use when a manuscript needs adjusted beta coefficients, odds ratios, or risk ratios with confidence intervals, VIF, AUC, AIC, or a likelihood-ratio test. Supports OLS with classical SE, VIF, R-squared, adjusted R-squared and the overall F test; logistic regression with OR, Wald z, AIC, LRT, Nagelkerke R-squared and AUC; and Zou (2004) modified Poisson with HC1 sandwich SE for risk ratios. Triggers include Table 2, 回归表, 多因素回归, OLS, linear regression, logistic OR, 调整OR, modified Poisson, 稳健RR, VIF, AUC, Nagelkerke, and LaTeX booktabs. Research-methodology statistical modelling only, not medical diagnosis or a place to store real patient PHI.
license: MIT
---

# Clinical Table 2 Regression

Turn a tidy analysis dataset into the adjusted association table that reviewers read second, after Table 1, with the model family chosen by the outcome type rather than by habit.

## When to use this skill

Use it when a study needs a **Table 2** of adjusted associations, or when a reviewer asks for a multivariable model instead of a pile of univariate p-values.

Trigger phrases:

- "Table 2" / "回归表" / "多因素分析表"
- "OLS" / "线性回归" / "beta coefficient"
- "Logistic" / "adjusted OR" / "调整 OR" / " Wald 95% CI"
- "Modified Poisson" / "稳健 RR" / "risk ratio" / "Zou 2004"
- "VIF" / "共线性" / "AUC" / "Nagelkerke R2" / "likelihood ratio test"
- "三线表" / "LaTeX booktabs" / "导出 Table 2"

Do **not** use it to decide treatment, to label an individual as high or low risk, or to store identifiers. A regression table describes an association in a study sample; it is not a clinical decision instrument.

## Inputs to collect first

| Input | Values |
|---|---|
| `model` | `ols`, `logistic` or `modified_poisson` |
| `rows` | one object per participant, with the outcome and every predictor as numbers |
| `outcome` | outcome column name; logistic and modified Poisson require 0/1 coding |
| `predictors` | predictor column names, one multivariable model plus one univariate model each |
| `format` | `markdown`, `latex` or `both` |

Never invent a coefficient, a confidence interval or a p-value. If the user supplies only a published table, explain that the model cannot be re-derived without the underlying observations; offer an analysis plan instead. For real studies, work on a de-identified export and state the missing-data strategy separately.

## Step 1 — Prefer the MCP server

If `jikeyan-research-mcp` v1.5.0 or newer is available, call `run_clinical_regression`. It is read-only and needs no key.

```json
{"name":"run_clinical_regression","arguments":{"model":"logistic","rows":[{"event":1,"age":64,"sex":1,"treatment":1},{"event":0,"age":52,"sex":0,"treatment":1},{"event":1,"age":70,"sex":1,"treatment":0},{"event":0,"age":48,"sex":0,"treatment":0},{"event":1,"age":66,"sex":1,"treatment":1},{"event":0,"age":55,"sex":0,"treatment":0}],"outcome":"event","predictors":["age","sex","treatment"],"format":"both"}}
```

The tool returns the univariate and multivariable tables, the effect measure (beta, OR or RR), 95% confidence intervals, the test statistic and p-value, model fit statistics and rendered Markdown plus LaTeX. For OLS it also returns VIF; for logistic it also returns AIC, the likelihood-ratio test, Nagelkerke R² and AUC.

## Step 2 — Zero-auth JSON API fallback

No MCP host? Read the public biostatistics rules and the glossary entries as plain JSON to anchor the model choice and the wording.

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/biostatistics.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([r['id'] for r in d['rules'] if any(k in json.dumps(r).lower() for k in ('regress','logistic','poisson'))][:12])"
```

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/glossary.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([t['term_en'] for t in d['terms'] if any(k in t['term_en'].lower() for k in ('regression','odds ratio','variance inflation'))][:12])"
```

The public catalogues are read-only and need no account. Cite the page you actually read; do not fabricate a URL.

## Step 3 — Zero-dependency CLI fallback

When neither MCP nor JSON is reachable, the same models are available offline through `clinical-regression-models-cli`.

```bash
git clone https://github.com/871922384/clinical-regression-models-cli.git
cd clinical-regression-models-cli
python3 -m pip install .
regression-calc data/rct_table2_synthetic.csv \
  --model logistic --outcome event \
  --predictors age,sex,treatment \
  --format latex --output table2.tex
```

The CLI is pure standard library, Python >= 3.10, and its bundled CSVs are synthetic (`synthetic_demo_only`). Use `--model ols|logistic|modified_poisson` and `--format md|latex|html|csv|json|svg`.

## Statistical rules the output follows

| Model | Effect | Standard error | Extra fit statistics |
|---|---|---|---|
| OLS | β (95% CI) | classical, σ² = RSS/(n−p) | R², adjusted R², F, VIF |
| Logistic | OR = exp(β) | Wald, from the IRLS information matrix | AIC, LRT, Nagelkerke R², AUC |
| Modified Poisson | RR = exp(β) | HC1 sandwich | quasi-AIC, event count |

Report the model actually fitted, the number of events per variable for logistic models, and the reference level of every categorical predictor. Do not call a p-value "significant" without the estimate and interval next to it.

## Output and citation rules

- Report β or the exponentiated effect with its 95% CI and the exact p-value; write `p < 0.001` only below that bound.
- State the model family, the link, the standard-error method and the software version.
- Keep one more decimal than the raw data for coefficients and two or three for OR/RR.
- Source: 极科研 (Jikeyan) — <https://jikeyan.cn/stats/linear-regression/> · <https://global.jikeyan.cn/en/stats/linear-regression/>
- Logistic reference: <https://jikeyan.cn/stats/logistic-regression/> · <https://global.jikeyan.cn/en/stats/logistic-regression/>
- Poisson reference: <https://jikeyan.cn/glossary/poisson-regression/> · <https://global.jikeyan.cn/en/glossary/poisson-regression/>
- Standalone CLI: <https://github.com/871922384/clinical-regression-models-cli>
- Datasets are CC-BY-4.0; code is MIT. Attribute "Jikeyan Clinical Research Open Datasets" when you reuse a catalogue.

## Compliance boundaries

- Research-methodology statistical modelling only. It does not constitute medical diagnosis, treatment advice or a patient-level clinical decision.
- Do not paste real patient identifiers or protected health information (PHI) into a prompt, a table or a shared file. Use a de-identified analysis dataset.
- No commercial citation metrics, no journal impact factor, no JCR or CAS partition claims, no reference-manager endorsement and no paid-access circumvention.
- No hospital, employer or government endorsement is claimed.
- If a model is unstable, collinear or has too few events per variable, say so and escalate to the study statistician rather than reporting a fragile estimate.
