---
name: clinical-table1-generator
description: Generate a publication-ready clinical Table 1 (baseline characteristics) from tidy participant-level observations, with Mean ± SD and Welch t or one-way ANOVA for normal continuous variables, Median [Q1, Q3] with R type-7 quantiles and tie-corrected Mann-Whitney U or Kruskal-Wallis H for skewed variables, n (%) with Pearson chi-square or automatic two-sided Fisher exact for small 2×2 tables, missing-value counts, standardized mean differences, and Markdown or LaTeX booktabs output. Use when a manuscript needs "Table 1", baseline characteristics, a demographics table, a balance table before propensity matching, or a reviewer asks for SMD, IQR or exact-test columns. Triggers include Table 1, 基线表, 基线特征, 人口学表, mean ± SD, median IQR, SMD, Fisher exact, and booktabs. Research-methodology statistical typesetting only, not medical diagnosis or a place to store real patient PHI.
license: MIT
---

# Clinical Table 1 Generator

Turn a tidy analysis dataset into the baseline-characteristics table that every reviewer reads first, with the test chosen by variable type and group count rather than by habit.

## When to use this skill

Use it whenever a study needs a **Table 1**, a demographics/baseline table, or a pre-matching balance table.

Trigger phrases:

- "Table 1" / "基线表" / "基线特征" / "人口学表"
- "Mean ± SD" / "中位数和四分位数" / "median [Q1, Q3]"
- "Which test for baseline?" / "基线比较用什麼检验"
- "SMD column" / "标准化均数差" / "Table 1 加 SMD"
- "Fisher exact" / "卡方" / "small expected counts"
- "LaTeX booktabs" / "三线表" / "导出 Word 或 Overleaf"

Do **not** use it to decide treatment, to label a patient as high or low risk, or to store identifiers. Table 1 describes a study sample; it is not a clinical instrument.

## Inputs to collect first

| Input | Values |
|---|---|
| `rows` | one object per participant, with the group label and the variable values |
| `group_field` | the grouping column, default `group` |
| `continuous` | columns to summarise as Mean ± SD (normal) |
| `nonnormal` | columns to summarise as Median [Q1, Q3] (skewed) |
| `categorical` | columns to summarise as n (%) |
| `include_smd` | whether to add the SMD column, default true |
| `format` | `markdown`, `latex` or `both` |

Never invent a value, a group label or a p-value. If the user supplies only a published table, explain that a table cannot be re-derived without the underlying observations; offer a reconstruction plan instead. For real studies, work on a de-identified export.

## Step 1 — Prefer the MCP server

If `jikeyan-research-mcp` v2.1.0 or newer is available, call `generate_clinical_table1`. It is read-only and needs no key.

```json
{"name":"generate_clinical_table1","arguments":{"rows":[{"group":"A","age":30,"los_days":2,"sex":"F"},{"group":"A","age":38,"los_days":5,"sex":"M"},{"group":"B","age":40,"los_days":1,"sex":"M"},{"group":"B","age":48,"los_days":6,"sex":"M"}],"group_field":"group","continuous":["age"],"nonnormal":["los_days"],"categorical":["sex"],"include_smd":true,"format":"both"}}
```

The tool returns overall and per-group summaries, the test name, statistic, df and p-value for each variable, missing counts, continuous/binary/multi-category SMD, and rendered Markdown plus LaTeX. Numeric columns are auto-classified only when no column list is supplied; explicit lists always win.

## Step 2 — Zero-auth JSON API fallback

No MCP host? Read the public biostatistics rules and the Table 1 reporting phrases as plain JSON to anchor the variable types and the wording.

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/biostatistics.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([r['id'] for r in d['rules'] if 'table' in json.dumps(r).lower() or 'baseline' in json.dumps(r).lower()][:8])"
```

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/glossary.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([t['term_en'] for t in d['terms'] if 'standardized' in t['term_en'].lower() or 'smd' in t['term_en'].lower()][:8])"
```

The public catalogues are read-only and need no account. Cite the page you actually read; do not fabricate a URL.

## Step 3 — Zero-dependency CLI fallback

When neither MCP nor JSON is reachable, the same statistics are available offline through `clinical-table1-baseline-cli`.

```bash
git clone https://github.com/871922384/clinical-table1-baseline-cli.git
cd clinical-table1-baseline-cli
python3 -m pip install .
table1-calc data/rct_baseline_synthetic.csv \
  --group arm \
  --continuous age,bmi,egfr \
  --nonnormal los_days \
  --categorical sex,severity \
  --smd --missing --format latex --output table1.tex
```

The CLI is pure standard library, Python >= 3.10, and its bundled CSVs are synthetic (`synthetic_demo_only`). Use `--format md|latex|html|csv|json|svg` for the output you need.

## Statistical rules the output follows

| Variable | Display | 2 groups | 3+ groups |
|---|---|---|---|
| Normal continuous | Mean ± SD | Welch *t* | One-way ANOVA *F* |
| Skewed continuous | Median [Q1, Q3], type-7 | Mann-Whitney *U* (tie-corrected) | Kruskal-Wallis *H* (tie-corrected) |
| Categorical | n (%) | Pearson χ²; exact Fisher when any 2×2 expected count < 5 | Pearson χ² |

SMD is reported for continuous (mean/SD pooled), binary and multi-category variables. A common balance rule of thumb is |SMD| < 0.10, but state the threshold you used.

## Output and citation rules

- Report the test actually run, its statistic and df, and the exact p-value; write `p < 0.001` only below that bound.
- State whether continuous variables were tested for normality or classified a priori; the auto heuristic is a convenience, not a formal test.
- Keep one decimal place beyond the raw data for means and SDs, and report IQR with the same precision as the median.
- Source: 极科研 (Jikeyan) — <https://jikeyan.cn/phrases/baseline-table-one/> · <https://global.jikeyan.cn/en/phrases/baseline-table-one/>
- SMD reference: <https://jikeyan.cn/glossary/smd-hedges-g/>
- Standalone CLI: <https://github.com/871922384/clinical-table1-baseline-cli>
- Datasets are CC-BY-4.0; code is MIT. Attribute "Jikeyan Clinical Research Open Datasets" when you reuse a catalogue.

## Compliance boundaries

- Research-methodology statistical typesetting only. It does not constitute medical diagnosis, treatment advice or a clinical decision.
- Do not paste real patient identifiers or protected health information (PHI) into a table, a prompt or a shared file. Use a de-identified analysis dataset.
- No commercial citation metrics, no journal impact factor, no JCR or CAS partition claims, no reference-manager endorsement and no paywall circumvention.
- No hospital, employer or government endorsement is claimed.
- If a result looks clinically surprising, escalate to the study statistician and the ethics committee; do not present it as a finding on its own.
