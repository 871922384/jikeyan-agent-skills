---
name: clinical-agreement-and-randomization
description: Plan reproducible randomized allocation and evaluate inter-rater agreement or scale reliability. Use when a protocol needs simple, permuted-block or stratified randomization with a SHA-256 audit digest and a CONSORT methods draft, or when a measurement study needs Cohen or weighted kappa with Gwet AC1, all six Shrout-Fleiss ICC forms, Bland-Altman limits of agreement with Lin concordance correlation, or Cronbach alpha with the Feldt confidence interval. Triggers include 随机分组, 区组随机, 分层随机, allocation concealment, SHA-256, CONSORT randomization, kappa, 加权kappa, Gwet AC1, ICC, Bland-Altman, 一致性, Lin CCC, Cronbach alpha, 信度, and 内部一致性. Research-methodology teaching and protocol planning only; a real trial must follow GCP with independent statistician double-checking.
license: MIT
---

# Clinical Agreement and Randomization

Two jobs that decide whether a study is credible before any outcome is analysed: a reproducible allocation sequence, and a measurement instrument whose agreement and reliability are quantified rather than assumed.

## When to use this skill

Use it for **randomization planning** or for **agreement / reliability analysis** of ratings, methods or questionnaire items.

Trigger phrases:

- "随机分组" / "区组随机" / "分层随机" / "随机化方案"
- "allocation concealment" / "block size" / "1:1 或 2:1 分配"
- "CONSORT 随机化方法段" / "可复现随机序列" / "审计摘要"
- "kappa" / "加权 kappa" / "Gwet AC1" / "一致性系数"
- "ICC" / "组内相关系数" / "6 型 ICC"
- "Bland-Altman" / "一致性界限" / "Lin CCC"
- "Cronbach alpha" / "信度" / "内部一致性" / "剔除某题后的 alpha"

Do **not** use the randomization output as the actual allocation system for a live trial, and do not use the agreement output to certify an instrument for clinical use. Both are research-methodology planning and evaluation aids.

## Inputs to collect first

| Task | Inputs |
|---|---|
| Randomization | `method` (`simple`/`block`/`stratified`), `arms`, `ratio`, `n` (≤ 2,000), optional `block_sizes`, optional `strata`, `seed` |
| Kappa | `rater1`, `rater2`, optional `weights` (`none`/`linear`/`quadratic`) |
| ICC | `ratings` as an n × k matrix, one row per subject and one column per rater |
| Bland-Altman | `method1`, `method2` as paired numeric arrays |
| Cronbach | `items` as an n × k matrix, one row per subject and one column per item |

Never invent a rating, a block, a digest or a confidence interval. For a real trial, the allocation list must be produced and held by a validated system with concealed block sizes, not by a chat transcript.

## Step 1 — Prefer the MCP server

If `jikeyan-research-mcp` v2.1.0 or newer is available, call `generate_rct_randomization` and `evaluate_agreement_reliability`. Both are read-only and need no key.

```json
{"name":"generate_rct_randomization","arguments":{"method":"stratified","arms":["Treatment","Control"],"ratio":[1,1],"n":120,"block_sizes":[4,6],"strata":{"center":["C1","C2"],"risk":["low","high"]},"seed":20270101}}
```

```json
{"name":"evaluate_agreement_reliability","arguments":{"method":"icc","ratings":[[10,11,10],[12,12,13],[14,13,15],[16,15,16],[18,19,17],[20,19,21],[22,23,21],[24,23,25],[26,25,26],[28,29,27]]}}
```

The randomization tool returns the full allocation list, per-arm and per-stratum balance, block-size distribution, a canonical allocation CSV with a SHA-256 digest and a CONSORT methods paragraph draft. The agreement tool returns kappa with Gwet AC1, all six ICC forms with F and p, Bland-Altman bias and limits of agreement with confidence intervals plus Lin CCC, or Cronbach alpha with the Feldt interval and alpha-if-item-deleted.

## Step 2 — Zero-auth JSON API fallback

No MCP host? Read the public biostatistics rules and glossary entries as plain JSON to anchor the method and the reporting wording.

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/biostatistics.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([r['id'] for r in d['rules'] if any(k in json.dumps(r).lower() for k in ('agreement','kappa','icc','reliab','random'))][:12])"
```

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/glossary.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([t['term_en'] for t in d['terms'] if any(k in t['term_en'].lower() for k in ('kappa','intraclass','bland','cronbach','randomization','allocation'))][:12])"
```

The public catalogues are read-only and need no account. Cite the page you actually read; do not fabricate a URL.

## Step 3 — Zero-dependency CLI fallback

When neither MCP nor JSON is reachable, the same calculations are available offline through two standalone CLIs.

```bash
git clone https://github.com/871922384/clinical-trial-randomization-cli.git
cd clinical-trial-randomization-cli
python3 -m pip install .
randomize-calc --method stratified --arms Treatment,Control --ratio 1:1 \
  --n 120 --block-sizes 4,6 --strata center=C1,C2 --strata risk=low,high \
  --seed 20270101 --output allocation.csv
```

```bash
git clone https://github.com/871922384/clinical-agreement-reliability-cli.git
cd clinical-agreement-reliability-cli
python3 -m pip install .
agreement-calc --method kappa --input ratings_synthetic.csv --weights quadratic
```

Both CLIs are pure standard library, Python >= 3.10, and their bundled CSVs are synthetic (`synthetic_demo_only`). The randomization CLI verifies the SHA-256 digest; the agreement CLI also draws SVG Bland-Altman and ICC plots.

## Statistical rules the output follows

| Method | Estimate | Interval / test |
|---|---|---|
| Cohen kappa | (P₀ − Pₑ)/(1 − Pₑ) | jackknife SE and 95% CI |
| Gwet AC1 | (P₀ − Pₑ)/(1 − Pₑ), prevalence-robust Pₑ | jackknife SE and 95% CI |
| ICC | six Shrout-Fleiss forms | two-way ANOVA F, p, 95% CI |
| Bland-Altman | bias and 95% LoA | t-based CI for bias; Bland-Altman CI for LoA |
| Lin CCC | 2s₁₂/(s₁² + s₂² + (m₁ − m₂)²) | point estimate with Pearson r |
| Cronbach alpha | k/(k−1)(1 − Σsᵢ²/s²) | Feldt 95% CI |

For kappa, state the weighting scheme and the category ordering. For ICC, state which form matches the design (one-way vs two-way, single vs average rater) instead of reporting the largest value. For Bland-Altman, plot differences against means before interpreting the limits.

## Output and citation rules

- Report the exact method, the estimate, its interval and the sample size; do not report a coefficient without its definition.
- For randomization, report the seed, block sizes, stratification factors, digest and the date the list was locked.
- Source: 极科研 (Jikeyan) — <https://jikeyan.cn/glossary/randomization/> · <https://global.jikeyan.cn/en/glossary/randomization/>
- Stratified reference: <https://jikeyan.cn/glossary/stratified-randomization/> · <https://global.jikeyan.cn/en/glossary/stratified-randomization/>
- CONSORT reference: <https://jikeyan.cn/stats/consort-rct-reporting/> · <https://global.jikeyan.cn/en/stats/consort-rct-reporting/>
- Agreement reference: <https://jikeyan.cn/stats/cohens-kappa-icc/> · <https://global.jikeyan.cn/en/stats/cohens-kappa-icc/>
- Reliability reference: <https://jikeyan.cn/stats/cronbachs-alpha-reliability/> · <https://global.jikeyan.cn/en/stats/cronbachs-alpha-reliability/>
- Randomization CLI: <https://github.com/871922384/clinical-trial-randomization-cli>
- Agreement CLI: <https://github.com/871922384/clinical-agreement-reliability-cli>
- Datasets are CC-BY-4.0; code is MIT. Attribute "Jikeyan Clinical Research Open Datasets" when you reuse a catalogue.

## Compliance boundaries

- Research-methodology teaching and protocol planning only. A real trial must follow GCP, a validated randomization system and independent statistician double-checking.
- The agreement output is not a diagnostic instrument, medical advice or a certification for clinical use.
- Do not paste real patient identifiers or protected health information (PHI) into a rating matrix, an allocation list or a prompt.
- No commercial citation metrics, no journal impact factor, no JCR or CAS partition claims, no reference-manager endorsement and no paid-access circumvention.
- No hospital, employer or government endorsement is claimed.
- If allocation or agreement results look implausible, stop and escalate to the trial statistician before unblinding or publishing.
