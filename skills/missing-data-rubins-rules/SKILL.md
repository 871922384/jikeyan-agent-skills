---
name: missing-data-rubins-rules
description: Pool multiply imputed estimates with Rubin's Rules and the Barnard-Rubin small-sample correction, and stress-test a binary result with a tipping-point analysis. Use when a study reports several imputations and needs a pooled estimate, standard error, confidence interval, p-value, relative increase in variance, fraction of missing information and adjusted degrees of freedom, or when reviewers ask how much missing data would change the conclusion. Triggers include multiple imputation, Rubin's rules, Barnard-Rubin, FMI, RIV, pooling, 多重插补, 合并, 缺失数据, 缺失比例, tipping point, best-case, worst-case, and sensitivity analysis. Research-methodology statistics only, not medical diagnosis, and never a place to store patient identifiers or PHI.
license: MIT
---

# Missing Data, Rubin's Rules and Tipping Points

Pool the output of a multiple-imputation model correctly, then show how fragile the result is to plausible departures from the missing-at-random assumption.

## When to use this skill

Use it when a manuscript reports `m >= 2` imputations and needs a single pooled estimate with a valid standard error, or when a reviewer asks for a sensitivity analysis of a binary outcome under worst-case imputation.

Trigger phrases:

- "multiple imputation" / "多重插补" / "MI"
- "Rubin's rules" / "Rubin 合并" / "合并规则"
- "Barnard-Rubin" / "adjusted degrees of freedom" / "调整自由度"
- "FMI" / "fraction of missing information" / "缺失信息比例"
- "RIV" / "relative increase in variance" / "相对方差增量"
- "tipping point" / "best-case" / "worst-case" / "临界点"
- "missing at random" / "MAR" / "随机缺失"

Do **not** use it to impute individual patient values, to diagnose a patient, or to decide treatment. It pools study-level estimates and describes sensitivity, not a person.

## Inputs to collect first

| Input | Values |
|---|---|
| `imputations` | at least two objects, each with `estimate` and exactly one of `se` or `variance` |
| `df_com` | complete-data degrees of freedom for the Barnard-Rubin correction; default 1e6 |
| `alpha` | confidence level, default 0.05 |
| `tipping_binary` | optional `e1`, `n1_obs`, `n1_miss`, `e0`, `n0_obs`, `n0_miss`, `alpha` |

Never fabricate an imputation, a standard error or a complete-data degrees-of-freedom value. If the user supplies only a pooled result, explain that Rubin's Rules cannot be reconstructed without the per-imputation estimates and variances.

## Step 1 — Prefer the MCP server

If `jikeyan-research-mcp` v1.6.0 or newer is available, call `pool_multiple_imputation_rubin`. It is read-only and needs no key.

```json
{"name":"pool_multiple_imputation_rubin","arguments":{"imputations":[{"estimate":1.20,"se":0.20},{"estimate":1.50,"se":0.2236},{"estimate":1.35,"se":0.2121},{"estimate":1.40,"se":0.2168},{"estimate":1.45,"se":0.2074}],"df_com":100,"alpha":0.05}}
```

The tool returns Q̄, Ū, B, T, pooled SE, RIV, λ, FMI, df_old, df_obs, df_adj, a t-based 95% CI and a two-sided p-value. With `tipping_binary` it also returns the MAR anchor, best-case, worst-case and a 5×5 grid with a significance/direction flip summary.

## Step 2 — Zero-auth JSON API fallback

No MCP host? Read the public glossary entries as plain JSON to anchor the missing-data vocabulary and the reporting wording.

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/glossary.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([t['term_en'] for t in d['terms'] if any(k in t['term_en'].lower() for k in ('imputation','missing','rubin'))][:12])"
```

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/biostatistics.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([r['id'] for r in d['rules'] if 'missing' in json.dumps(r).lower()][:12])"
```

The catalogues are read-only and need no account. Cite the page you actually read; do not fabricate a URL.

## Step 3 — Zero-dependency CLI fallback

When neither MCP nor JSON is reachable, the same pooling and tipping-point logic is available offline through `missing-data-rubins-rules-cli`.

```bash
git clone https://github.com/871922384/missing-data-rubins-rules-cli.git
cd missing-data-rubins-rules-cli
python3 -m pip install .
rubin-calc examples/imputations_synthetic.json --df-com 100 --format md
```

The CLI is pure standard library and its bundled inputs are synthetic (`synthetic_demo_only`).

## Statistical rules the output follows

- `Q̄ = mean(Q_i)`, `Ū = mean(U_i)`, `B = var(Q_i)`, `T = Ū + (1 + 1/m) B`.
- `RIV = (1 + 1/m) B / Ū` and `λ = (1 + 1/m) B / T`.
- `df_old = (m - 1) / λ²`; `df_obs = (df_com + 1)/(df_com + 3) * df_com * (1 - λ)`; `df_adj = df_obs * df_old / (df_obs + df_old)`.
- `FMI = λ + 2(1 - λ)/(df_old + 3)`.
- The CI and p-value use the t distribution with `df_adj`, not a normal approximation.

Report `m`, the pooling method, the complete-data df assumption and whether the Barnard-Rubin correction was applied.

## Output and citation rules

- Report the pooled estimate, pooled SE, 95% CI, p-value, RIV, λ, FMI and both df values.
- State whether the CI uses `df_old` or `df_adj`; default to `df_adj` for small `m` or modest `df_com`.
- For tipping points, state the direction assumption and the number of missing events varied in each arm.
- Source: 极科研 (Jikeyan) — <https://jikeyan.cn/glossary/multiple-imputation/> · <https://global.jikeyan.cn/en/glossary/multiple-imputation/>
- MAR reference: <https://jikeyan.cn/glossary/missing-at-random/> · <https://global.jikeyan.cn/en/glossary/missing-at-random/>
- Standalone CLI: <https://github.com/871922384/missing-data-rubins-rules-cli>
- Datasets are CC-BY-4.0; code is MIT. Attribute "Jikeyan Clinical Research Open Datasets" when you reuse a catalogue.

## Compliance boundaries

- Research-methodology statistics only. It does not constitute medical diagnosis, treatment advice or a patient-level clinical decision.
- Do not paste real patient identifiers or protected health information (PHI) into a prompt, a table or a shared file; use a de-identified analysis dataset.
- No commercial citation metrics, no journal impact factor, no JCR or CAS partition claims, no reference-manager endorsement and no paid-access circumvention.
- No hospital, employer or government endorsement is claimed.
- If the imputation model is misspecified or the tipping-point grid does not include plausible departures, say so and escalate to the study statistician rather than presenting a fragile pooled estimate as definitive.
