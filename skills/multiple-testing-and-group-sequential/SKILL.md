---
name: multiple-testing-and-group-sequential
description: Control family-wise error and false discovery across multiple endpoints, subgroups or interim looks. Use when a study needs Bonferroni, Holm, Hochberg, Hommel, Sidak, Benjamini-Hochberg or Benjamini-Yekutieli adjusted p-values with R stats::p.adjust parity, or Lan-DeMets O'Brien-Fleming, Pocock or Hwang-Shih-DeCani group-sequential efficacy boundaries with cumulative alpha spent and nominal p boundaries. Triggers include multiple testing, multiplicity, FDR, Bonferroni, Holm, Hochberg, Hommel, Sidak, Benjamini-Hochberg, Benjamini-Yekutieli, p.adjust, group sequential, interim analysis, alpha spending, O'Brien-Fleming, Pocock, HSD, 多重检验, 多重比较, 成组序贯, 期中分析, 边界, and 假阳性控制. Research-methodology statistics only, not medical diagnosis or a patient-level treatment decision.
license: MIT
---

# Multiple Testing and Group-Sequential Boundaries

Choose and apply a multiplicity strategy that matches the study design, then report adjusted p-values or sequential boundaries that a reviewer can reproduce.

## When to use this skill

Use it when there are several primary or secondary endpoints, several treatment arms, repeated looks at accumulating data, or a subgroup claim that needs a multiplicity statement.

Trigger phrases:

- "multiple testing" / "multiplicity" / "多重检验" / "多重比较"
- "FDR" / "false discovery rate" / "假发现率"
- "Bonferroni" / "Holm" / "Hochberg" / "Hommel" / "Sidak"
- "Benjamini-Hochberg" / "BH" / "Benjamini-Yekutieli" / "BY"
- "p.adjust" / "adjust p-values" / "校正 p 值"
- "group sequential" / "成组序贯" / "interim analysis" / "期中分析"
- "alpha spending" / "消耗函数" / "O'Brien-Fleming" / "Pocock" / "HSD"
- "stopping boundary" / "Z boundary" / "临界值"

Do **not** use it to choose which endpoint to report after seeing the data, to hide a non-significant result, or to make a patient-level decision. Multiplicity control is a pre-specified analysis plan, not a post-hoc rescue.

## Inputs to collect first

| Input | Values |
|---|---|
| `mode` | `adjust` for a p-value vector, `spending` for sequential boundaries |
| `p_values` | one to 500 p-values in (0, 1); required in `adjust` mode |
| `labels` | optional endpoint or subgroup labels, same length as `p_values` |
| `methods` | any of `bonferroni`, `holm`, `hochberg`, `hommel`, `sidak`, `bh`, `by`; default all seven |
| `alpha` | family-wise or per-side error rate, default 0.05 |
| `looks` | strictly increasing information fractions in (0, 1]; required in `spending` mode |
| `family` | `of`, `pocock` or `hsd`; default `of` |
| `gamma` | HSD parameter, default -4 |

Never invent a p-value, an information fraction or a pre-specified method. If the method was not pre-specified, say so and present the result as sensitivity analysis, not as the primary claim.

## Step 1 — Prefer the MCP server

If `jikeyan-research-mcp` v2.1.0 or newer is available, call `adjust_multiple_testing_fdr`. It is read-only and needs no key.

```json
{"name":"adjust_multiple_testing_fdr","arguments":{"mode":"adjust","p_values":[0.01,0.04,0.03,0.005,0.2],"labels":["OS","PFS","ORR","AE","Subgroup"],"methods":["bonferroni","holm","hochberg","hommel","sidak","bh","by"],"alpha":0.05}}
```

```json
{"name":"adjust_multiple_testing_fdr","arguments":{"mode":"spending","looks":[0.25,0.5,0.75,1.0],"family":"of","alpha":0.05}}
```

In `adjust` mode the tool returns each method's adjusted p-values and significance flags, matching R `stats::p.adjust()` operation order and tie-breaking. In `spending` mode it returns cumulative alpha spent, incremental alpha, the two-sided Z boundary and the nominal two-sided p boundary at each look.

## Step 2 — Zero-auth JSON API fallback

No MCP host? Read the public glossary entries as plain JSON to anchor the multiplicity and interim-analysis vocabulary.

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/glossary.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([t['term_en'] for t in d['terms'] if any(k in t['term_en'].lower() for k in ('bonferroni','hochberg','false discovery','interim','alpha'))][:12])"
```

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/biostatistics.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([r['id'] for r in d['rules'] if 'multiple' in json.dumps(r).lower()][:12])"
```

The catalogues are read-only and need no account. Cite the page you actually read; do not fabricate a URL.

## Step 3 — Zero-dependency CLI fallback

When neither MCP nor JSON is reachable, the same corrections and boundaries are available offline through `clinical-multiple-testing-fdr-cli`.

```bash
git clone https://github.com/871922384/clinical-multiple-testing-fdr-cli.git
cd clinical-multiple-testing-fdr-cli
python3 -m pip install .
mt-calc adjust --p 0.01,0.04,0.03,0.005,0.2 --methods all --alpha 0.05
mt-calc spending --looks 0.25,0.5,0.75,1 --family of --alpha 0.05
```

The CLI is pure standard library and uses synthetic demo inputs (`synthetic_demo_only`).

## Statistical rules the output follows

- Bonferroni: `min(1, n * p)`.
- Holm: ascending order, `(n + 1 - i) * p_(i)`, cumulative maximum, cap at 1.
- Hochberg: descending order, `i * p_(i)`, cumulative minimum, cap at 1.
- Hommel: the exact R loop, including the `n = 2` Hochberg shortcut.
- Sidak: `-expm1(n * log1p(-p))`.
- BH: `n / rank * p`, cumulative minimum from the largest p.
- BY: BH multiplied by the harmonic sum `sum(1 / i)`.
- O'Brien-Fleming spending uses the per-side `alpha/2` budget with `z_(1 - alpha/4) / sqrt(t)` and the Armitage-McPherson recursion; at four equally spaced looks this gives 4.3326, 2.9631, 2.3590 and 2.0141.
- Pocock and HSD use their standard Lan-DeMets spending functions. All boundaries are two-sided symmetric; the nominal p boundary is `2 * (1 - Phi(z))`.

State the method, whether it controls family-wise error or FDR, the number of tests or looks, and whether the analysis was pre-specified.

## Output and citation rules

- Report every adjusted p-value alongside the raw p-value and the method name; never report an adjusted p-value without saying which method produced it.
- For sequential designs, report the information fraction, cumulative alpha spent, Z boundary and nominal p boundary at every look.
- Keep the number of tests or looks visible; do not silently drop a non-significant endpoint.
- Source: 极科研 (Jikeyan) — <https://jikeyan.cn/glossary/benjamini-hochberg-fdr/> · <https://global.jikeyan.cn/en/glossary/benjamini-hochberg-fdr/>
- Bonferroni reference: <https://jikeyan.cn/glossary/bonferroni-correction/> · <https://global.jikeyan.cn/en/glossary/bonferroni-correction/>
- Interim reference: <https://jikeyan.cn/glossary/interim-analysis/> · <https://global.jikeyan.cn/en/glossary/interim-analysis/>
- Standalone CLI: <https://github.com/871922384/clinical-multiple-testing-fdr-cli>
- Datasets are CC-BY-4.0; code is MIT. Attribute "Jikeyan Clinical Research Open Datasets" when you reuse a catalogue.

## Compliance boundaries

- Research-methodology statistics only. It does not constitute medical diagnosis, treatment advice or a patient-level clinical decision.
- Do not paste patient identifiers or protected health information (PHI) into a prompt, a table or a shared file.
- No commercial citation metrics, no journal impact factor, no JCR or CAS partition claims, no reference-manager endorsement and no paid-access circumvention.
- No hospital, employer or government endorsement is claimed.
- If the method was chosen after looking at the data, label the analysis as exploratory and escalate to the study statistician or data-monitoring committee rather than presenting it as confirmatory.
