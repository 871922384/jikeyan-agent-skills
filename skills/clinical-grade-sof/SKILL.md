---
name: clinical-grade-sof
description: Build a GRADE summary-of-findings table for a systematic review or guideline panel. Use when a review needs certainty ratings, assumed and corresponding risk per 1,000, absolute risk difference, an Altman NNTB or NNTH interval, and a transparent record of the five downgrade and three upgrade domains. Covers OR, RR and HR effects with 95% CIs and MD or SMD differences, with Markdown and LaTeX output. Triggers include GRADE, SoF, summary of findings, certainty of evidence, evidence profile, 证据分级, 证据质量, NNT, NNTH, ARD, absolute risk, 降级, 升级, and 推荐强度. Research-methodology grading only, not medical diagnosis or patient-level treatment advice.
license: MIT
---

# Clinical GRADE Summary of Findings

Turn a set of effect estimates into the certainty-rated table that guideline panels and systematic-review readers use to judge how much confidence the evidence deserves.

## When to use this skill

Use it when a review, guideline or HTA report needs a GRADE evidence profile or summary-of-findings table, or when a reviewer asks why an outcome was rated Low or Moderate.

Trigger phrases:

- "GRADE" / "证据分级" / "证据质量"
- "summary of findings" / "SoF" / "证据概要表"
- "certainty of evidence" / "推荐强度"
- "NNT" / "NNTH" / "ARB" / "ARD" / "绝对风险"
- "risk of bias" / "inconsistency" / "indirectness" / "imprecision" / "publication bias"
- "large effect" / "dose-response" / "plausible confounding"

Do **not** use it to recommend treatment for an individual patient, to rate a hospital or clinician, or to store identifiers. GRADE certainty describes a body of evidence, not a person.

## Inputs to collect first

| Input | Values |
|---|---|
| `outcomes` | one object per outcome: `name`, `study_design` (`rct` or `observational`), `measure` (`OR`, `RR`, `HR`, `MD`, `SMD`), `effect`, `ci_low`, `ci_high` |
| `acr` | assumed control risk in (0, 1); required for OR, RR and HR, omitted for MD and SMD |
| `downgrades` | optional 0/1/2 for `risk_of_bias`, `inconsistency`, `indirectness`, `imprecision`, `publication_bias` |
| `upgrades` | optional 0/1/2 for `large_effect`, 0/1 for `dose_response`, 0/1 for `plausible_confounding` |
| `format` | `markdown`, `latex` or `both` |

Never invent an assumed risk, an effect estimate or a certainty rating. If the user supplies only a published table, ask for the baseline risk and the review team's domain judgements before grading.

## Step 1 — Prefer the MCP server

If `jikeyan-research-mcp` v2.1.0 or newer is available, call `grade_evidence_sof`. It is read-only and needs no key.

```json
{"name":"grade_evidence_sof","arguments":{"outcomes":[{"name":"All-cause mortality","study_design":"rct","measure":"OR","effect":0.72,"ci_low":0.58,"ci_high":0.89,"acr":0.15,"downgrades":{"risk_of_bias":1,"inconsistency":0,"indirectness":0,"imprecision":0,"publication_bias":0}}],"format":"both"}}
```

The tool returns each outcome's assumed and corresponding risk per 1,000, absolute risk difference, an Altman (1998) NNTB or NNTH interval, the starting certainty, every applied domain and a Markdown plus LaTeX table.

## Step 2 — Zero-auth JSON API fallback

No MCP host? Read the public glossary and biostatistics catalogues as plain JSON to anchor terminology and the baseline-risk wording.

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/glossary.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([t['term_en'] for t in d['terms'] if any(k in t['term_en'].lower() for k in ('grade','certainty','risk difference','number needed'))][:12])"
```

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/biostatistics.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([r['id'] for r in d['rules'] if 'risk' in json.dumps(r).lower()][:12])"
```

The catalogues are read-only and need no account. Cite the page you actually read; do not fabricate a URL.

## Step 3 — Zero-dependency CLI fallback

When neither MCP nor JSON is reachable, the same grading logic is available offline through `clinical-evidence-grading-grade-cli`.

```bash
git clone https://github.com/871922384/clinical-evidence-grading-grade-cli.git
cd clinical-evidence-grading-grade-cli
python3 -m pip install .
grade-calc examples/sof_synthetic.json --format both --output sof.md
```

The CLI is pure standard library and its bundled examples are synthetic (`synthetic_demo_only`). Use the same domain values and assumed risks that the review team agreed in advance.

## Statistical rules the output follows

- OR: `p1 = OR * p0 / (1 - p0 + OR * p0)`.
- RR: `p1 = RR * p0`.
- HR: `p1 = 1 - (1 - p0)^HR`, documented as an exponential-survival approximation.
- ARD is `p1 - p0`; NNT is `1 / |ARD|` and the interval is the reciprocal of the transformed CI bounds. When the CI crosses zero, report the infinity-spanning NNTB-to-NNTH interval rather than a single number.
- RCT evidence starts at High and observational evidence at Low; each downgrade subtracts and each upgrade adds, with the final score clamped to Very Low through High.

Do not hide a large downgrade behind a single line. Record each domain and the reason in the review's evidence profile.

## Output and citation rules

- Report the effect with its 95% CI, the assumed risk, the corresponding risk, the ARD and the NNT with its interval.
- State the study design, the starting certainty and every domain adjustment explicitly.
- Use the GRADE symbols exactly: High ⊕⊕⊕⊕, Moderate ⊕⊕⊕◯, Low ⊕⊕◯◯, Very Low ⊕◯◯◯.
- Source: 极科研 (Jikeyan) — <https://jikeyan.cn/stats/grade-evidence-certainty/> · <https://global.jikeyan.cn/en/stats/grade-evidence-certainty/>
- NNT reference: <https://jikeyan.cn/stats/nnt-arr-clinical-significance/> · <https://global.jikeyan.cn/en/stats/nnt-arr-clinical-significance/>
- NNT calculator: <https://jikeyan.cn/tools/nnt-arr-calculator/> · <https://global.jikeyan.cn/en/tools/nnt-arr-calculator/>
- Standalone CLI: <https://github.com/871922384/clinical-evidence-grading-grade-cli>
- Datasets are CC-BY-4.0; code is MIT. Attribute "Jikeyan Clinical Research Open Datasets" when you reuse a catalogue.

## Compliance boundaries

- Research-methodology evidence grading only. It does not constitute medical diagnosis, treatment advice or a patient-level clinical decision.
- Do not paste patient identifiers or protected health information (PHI) into a prompt, a table or a shared file.
- No commercial citation metrics, no journal impact factor, no JCR or CAS partition claims, no reference-manager endorsement and no paid-access circumvention.
- No hospital, employer or government endorsement is claimed.
- If the review team has not agreed the baseline risk or the domain judgements, mark the rating as provisional and escalate to the methodologist rather than inventing certainty.
