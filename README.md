# jikeyan-agent-skills

**28 open-source Agent Skills for evidence-grade clinical research, literature work and shift scheduling.** One line installs them into any agent that reads `SKILL.md` — Claude Code, Codex, Cursor, OpenCode, Windsurf, OpenClaw, DeepSeek Harness, Dify, Coze and friends. The v1.8.0 set adds a local-first multi-source literature workflow with zero-hallucination citation verification and Workbench handoff, and a full systematic-review screening pipeline from de-duplication to PRISMA 2020, RoB 2 and forest-plot synthesis — on top of prediction-model calibration, longitudinal LMM and cluster-RCT design, dose-response curves, parametric survival, interrupted time series, nonparametric exact tests, Table 1 / Table 2, meta-analysis, diagnostic accuracy, GRADE, multiple imputation, competing risks, network meta-analysis and reproducible randomization.

```bash
npx skills add 871922384/jikeyan-agent-skills
```

[English](#english) · [简体中文](#中文说明)

| | |
|---|---|
| **Skills** | 28 |
| **Release** | `v1.8.0` |
| **MCP tools** | 37 read-only tools, zero authentication by default; optional local Academic BYOK |
| **Live Workbench** | <https://global.jikeyan.cn/en/workbench/> |
| **Data records** | 49 statistical rules · 204 checklist items · 128 sentence patterns · 120 glossary terms · 7,500 journals · 21 shift templates · 141 holidays |
| **Authentication** | none by default — no key, no account, no telemetry |
| **Transport** | MCP over stdio, or a plain `GET` to static JSON / REST |
| **Licence** | MIT (code) · CC-BY-4.0 (datasets) |

---

## English

### What this is

Twenty-eight standard Agent Skill directories. Each one ships a `SKILL.md` with YAML frontmatter, explicit trigger conditions, an MCP-first workflow with a zero-auth JSON / REST fallback, a citation contract, and compliance boundaries.

Under the hood: **`jikeyan-research-mcp` v2.1.0** (37 read-only tools over stdio, zero-auth by default, optional local Academic BYOK for higher throughput) and **static public JSON catalogs plus a zero-auth REST API** (one `GET`, no signup). The statistics and review skills also ship zero-dependency Python CLIs as a fallback, and the literature workflow hands off to a hosted, browser-local Workbench that keeps every project on your machine.

### Flagship ecosystem

Six repositories and one live application share the same zero-auth contracts. Everything below is MIT for code and CC-BY-4.0 for datasets.

| Repository | Version | What it is |
|---|---|---|
| [`jikeyan-scholar-workbench`](https://github.com/871922384/jikeyan-scholar-workbench) | `v1.0.0` | Local-first scholar workbench: multi-source search, legal OA full-text slicing, citation graph, auto-cite verifier, local SQLite workspace, `.jikeyan.json` export/import |
| [`jikeyan-research-mcp`](https://github.com/871922384/jikeyan-research-mcp) | `v2.1.0` | 37 read-only MCP tools over stdio, zero-auth default plus optional Academic BYOK (`OPENALEX_*`, `NCBI_*`, `SEMANTIC_SCHOLAR_API_KEY`, `UNPAYWALL_EMAIL`, `CROSSREF_MAILTO`) |
| [`dsh-jikeyan-scholar`](https://github.com/871922384/dsh-jikeyan-scholar) | `v1.0.0` | DeepSeek Harness plugin: 12 native zero-auth tools, pure ESM, zero runtime dependencies |
| [`jikeyan-plugin-codex`](https://github.com/871922384/jikeyan-plugin-codex) | `v1.0.0` | Multi-harness plugin for Codex, Claude Code, OpenClaw, Cursor, Windsurf, VS Code and A2A runtimes |
| [`dify-plugin-jikeyan-scholar`](https://github.com/871922384/dify-plugin-jikeyan-scholar) | `v1.0.0` | Dify / Coze / Custom GPT plugin with the `.difypkg` package |
| [`jikeyan-ide-extensions`](https://github.com/871922384/jikeyan-ide-extensions) | `v1.0.0` | IDE and agent extension pack: Trae, WorkBuddy, Coder, VS Code, Open VSX, Cursor, Windsurf, Kiro |
| **Global Workbench (live)** | — | <https://global.jikeyan.cn/en/workbench/> — eight-panel browser desk, project and checklist progress in local storage, no account |

### Install

```bash
# Any agent that implements the Agent Skills convention
npx skills add 871922384/jikeyan-agent-skills
```

**Claude Code** (native plugin marketplace)

```text
/plugin marketplace add 871922384/jikeyan-agent-skills
/plugin install jikeyan-agent-skills@jikeyan-agent-skills
```

**Codex / Cursor / OpenClaw / DeepSeek Harness / Antigravity**

Use the matching harness plugin above, or copy the directories:

```bash
git clone https://github.com/871922384/jikeyan-agent-skills.git
cp -R jikeyan-agent-skills/skills/* <your agent skills directory>/
```

Directory names differ by version (`~/.cursor/skills`, `~/.codex/skills`, `~/.openclaw/skills`, or a workspace `.agent/skills`). Use whatever your agent documents, or symlink `skills/` in.

**Dify / Coze** — install [`dify-plugin-jikeyan-scholar`](https://github.com/871922384/dify-plugin-jikeyan-scholar) and import the packaged `.difypkg`.

### The twenty-eight skills

| Skill | What it does | Primary tools |
|---|---|---|
| `clinical-biostatistics-selector` | Outcome type → test, effect size, assumptions, R + Python code; sample size with dropout inflation | `recommend_clinical_stat` · `calculate_sample_size` |
| `clinical-reporting-checklists` | 204 item-level checks across CONSORT, STROBE, PRISMA, STARD, TRIPOD, CARE; 8 protocol skeletons | `reporting_checklist` · `design_clinical_study_protocol` |
| `sci-medical-writing-phrasebank` | 128 bilingual IMRaD patterns and 120 biostatistics terms with definitions, formulas and reviewer pitfalls | `search_sci_phrasebank` · `lookup_clinical_glossary` |
| `open-medical-journal-finder` | 7,500 DOAJ + OpenAlex OA journals, 1,582 no-APC records, 41 discipline routes | `search_oa_medical_journals` · `lookup_doi_pmid` · `search_open_access` |
| `shift-work-ics-planner` | 21 shift cycles × 2027 holidays in 12 countries → `.ics`; 24 role guides | `generate_shift_cycle` · `get_2027_holiday_shift_calendar` |
| `clinical-meta-analysis` | Pool OR/RR/RD/MD/Hedges' g/HR with FE/DL/MH, Q/I²/τ², Egger and PRISMA | `run_meta_analysis` · `meta-analysis-calculator-cli` |
| `diagnostic-accuracy-and-dca` | 2×2 Clopper-Pearson/Wilson CIs, DeLong paired ROC, Vickers DCA, Brier calibration, STARD/TRIPOD | `evaluate_diagnostic_accuracy` · `diagnostic-test-accuracy-cli` |
| `clinical-survival-analysis` | KM Greenwood log-log CIs, log-rank/Breslow/Tarone-Ware, Cox with Harrell's C, RMST/ΔRMST | `calculate_survival_km_logrank` · `survival-analysis-km-logrank-cli` |
| `clinical-table1-generator` | Baseline Table 1 with Mean ± SD or Median [Q1, Q3], Welch/ANOVA/Mann-Whitney/Kruskal-Wallis, chi-square or exact Fisher, missing counts, SMD, Markdown + LaTeX booktabs | `generate_clinical_table1` · `clinical-table1-baseline-cli` |
| `propensity-score-matching-iptw` | PSM / IPTW covariate balance: means and SDs, SMD, variance ratio, |SMD| verdict, Kish ESS, weighted before/after | `evaluate_covariate_balance_psm` · `propensity-score-matching-cli` |
| `clinical-regression-table2` | Table 2 regression: OLS with VIF and R², logistic OR with AIC/LRT/Nagelkerke/AUC, Zou modified Poisson with HC1 robust RR, Markdown + LaTeX booktabs | `run_clinical_regression` · `clinical-regression-models-cli` |
| `clinical-agreement-and-randomization` | Reproducible RCT randomization (simple/block/stratified) with SHA-256 audit digest and CONSORT draft; kappa + Gwet AC1, six ICC forms, Bland-Altman + Lin CCC, Cronbach α | `generate_rct_randomization` · `evaluate_agreement_reliability` · `clinical-trial-randomization-cli` · `clinical-agreement-reliability-cli` |
| `clinical-grade-sof` | GRADE certainty and SoF: OR/RR/HR to assumed and corresponding risk, ARD, Altman NNT intervals, five downgrade and three upgrade domains, Markdown + LaTeX | `grade_evidence_sof` · `clinical-evidence-grading-grade-cli` |
| `missing-data-rubins-rules` | Rubin and Barnard-Rubin pooling: RIV, λ, FMI, adjusted df, t-based CI and p-value; binary tipping-point 5×5 grid | `pool_multiple_imputation_rubin` · `missing-data-rubins-rules-cli` |
| `multiple-testing-and-group-sequential` | Seven-method p-value adjustment with R `p.adjust` parity; O'Brien-Fleming, Pocock and HSD alpha spending with exact boundaries | `adjust_multiple_testing_fdr` · `clinical-multiple-testing-fdr-cli` |
| `clinical-competing-risks-cif` | Aalen-Johansen CIF with Aalen influence-function SE and log-log CIs, landmark 1 − KM bias, the CIF partition identity, and Gray's (1988) K-sample test | `analyze_competing_risks_cif` · `clinical-competing-risks-cif-cli` |
| `clinical-network-meta-analysis` | Rücker (2012) graph-theoretical NMA, multi-arm pseudoinverse down-weighting, FE / generalised DL τ², Q decomposition, all-pairs league table, P-scores and node-splitting | `run_network_meta_analysis` · `clinical-network-meta-analysis-cli` |
| `pubmed-clinical-queries` | Balanced PubMed / Europe PMC blocks for ten designs, PICO composition, broad/narrow presets, MeSH concept check and a PRISMA-S record | `build_pubmed_clinical_query` · `pubmed-mesh-clinical-queries-cli` |
| `prisma-2020-systematic-review` | PRISMA 2020 three-stage conservation flow SVG, three-level RIS/BibTeX/CSV de-duplication, Cochrane RoB 2 traffic-light and weighted summary, 27-item checklist | `generate_prisma_2020_flow` · `medical-systematic-review-prisma-cli` |
| `jikeyan-open-research-api` | Direct zero-auth calls to `global.jikeyan.cn/api/v1/*`: 750,000 OA papers with `.bib`/`.ris`, 30,956 MeSH descriptors, 27,063 OA journals, sample-size / 2×2 / GRADE calculators; Python + Node SDKs | `search_open_access` · `lookup_doi_pmid` · `jikeyan-open-api-sdk` · `clinical-biostatistics-r-templates` |
| `clinical-prediction-calibration-dca` | Binary model validation: CITL, Cox slope, O/E, Brier / scaled Brier (IPA), ICI/E50/E90, Spiegelhalter z, Hosmer-Lemeshow, DeLong AUC, Vickers DCA and Pencina NRI/IDI | `evaluate_model_calibration` · `clinical-predcal` |
| `clinical-longitudinal-lmm-cluster-rct` | Random-intercept LMM by ML/REML with Satterthwaite df, ICC(1) with Searle n0 and exact CI, DEFF / Eldridge unequal-cluster design effect, cluster-RCT power, RM-ANOVA with GG/HF corrections | `calculate_cluster_rct_icc` · `clinical-lmm` |
| `clinical-dose-response-curves` | 4PL/Hill and 5PL fits, probit/logit ED50 with Fieller intervals, EC10-90, Michaelis-Menten Vmax/Km, Bliss/HSA/Loewe synergy and combination indices | `clinical-dr` |
| `clinical-parametric-survival-aft` | Weibull, exponential, log-normal, log-logistic and Gompertz MLE, AFT time ratios, AIC/AICc/BIC selection, landmark survival, RMST / delta-RMST and HTA extrapolation | `calculate_survival_km_logrank` · `clinical-aft` |
| `clinical-quasi-experimental-its-did` | Interrupted time series with OLS / Newey-West HAC / AR(1) GLS, controlled ITS, TWFE DiD with CR1 clustered SEs, and event-study parallel-trend diagnostics | `run_interrupted_time_series` · `clinical-its-did` |
| `clinical-nonparametric-exact-tests` | Mann-Whitney with Hodges-Lehmann CI and Cliff's delta, paired Wilcoxon, Kruskal-Wallis with Dunn, Friedman, Fisher 2×2/R×C, Cochran-Armitage and Cochran's Q | `run_nonparametric_clinical_test` · `clinical-nonparam` |
| `jikeyan-scholar-workbench-workflow` | Local-first multi-source search (Europe PMC, OpenAlex, Crossref, ClinicalTrials.gov v2, optional Semantic Scholar / Unpaywall via local BYOK), DOI and title de-duplication, legal OA JATS section reading, citation-graph exploration, zero-hallucination citation verification, and `.jikeyan.json` / `?save_doi=` handoff to the Global Workbench | `search_multi_source_literature` · `read_oa_paper_fulltext_slice` · `explore_citation_graph` · `verify_and_auto_cite` · `search_clinical_trials_gov` · `jikeyan-workbench` |
| `jikeyan-systematic-review-screening` | Browser-local multi-database de-duplication and dual Title/Abstract screening, PRISMA 2020 four-rule conservation with a vector flow diagram, Cochrane RoB 2 traffic-light and weighted summary, then meta-analysis with forest plot, I²/τ², prediction interval, funnel plot and Egger | `generate_prisma_2020_flow` · `build_pubmed_clinical_query` · `prisma-review` · `meta-calc` |

Every skill's `SKILL.md` path is listed under [All skill files](#all-skill-files).

### Workbench handoff

The literature skill ends where the browser desk begins. Two handoff formats are supported, and neither uploads a record:

- **`.jikeyan.json`** — a human-readable, lossless project export from the local workbench CLI. Import it at the Workbench to continue with the same saved papers, notes and checklist state.
- **`?save_doi=` deep link** — a static link that pre-fills the save dialog for one paper: `save_doi`, `save_title`, `save_year`, `save_journal`, `save_url`, `save_pmid` and `save_pmcid`.

```bash
jikeyan-workbench workspace create "ARDS review"
jikeyan-workbench workspace save 1 --doi 10.1186/s13054-020-03322-5 --note "check Methods"
jikeyan-workbench workspace export 1 --out ards.jikeyan.json
```

The hosted Workbench at <https://global.jikeyan.cn/en/workbench/> keeps projects, saved papers, notes and checklist progress in browser-local storage; the local CLI keeps them in SQLite. No account, no upload, no telemetry.

### Optional Academic BYOK

Every tool works with **no key at all**. If a researcher wants more throughput or extra enrichment, seven optional channels can be set as local environment variables for the MCP server:

| Variable | Unlocks |
|---|---|
| `OPENALEX_API_KEY` | higher OpenAlex rate limit |
| `OPENALEX_MAILTO` | OpenAlex polite pool |
| `NCBI_API_KEY`, `NCBI_EMAIL` | higher NCBI rate limit |
| `SEMANTIC_SCHOLAR_API_KEY` | Semantic Scholar as a fifth search source with TLDR and citation counts |
| `UNPAYWALL_EMAIL` | Unpaywall v2 legal open-access link resolution |
| `CROSSREF_MAILTO` | Crossref polite pool |

Keys are read from the local process environment only. They are never logged, echoed, stored in this repository or transmitted to a Jikeyan server; the diagnostic tool `get_academic_byok_status` reports boolean configured flags and the official free registration URL for each channel. With none configured, all 37 tools remain fully available.

### MCP configuration

```json
{
  "mcpServers": {
    "jikeyan-research-mcp": {
      "command": "npx",
      "args": ["-y", "github:871922384/jikeyan-research-mcp"]
    }
  }
}
```

No environment variables, tokens or cookies are required. Read-only, no telemetry. Add the optional BYOK variables only if you want the extra throughput described above.

### Without MCP

```bash
python3 scripts/query_public_catalog.py check
python3 scripts/query_public_catalog.py stat --outcome binary --groups 2 --design independent
python3 scripts/query_public_catalog.py journals --subject cardiology --no-apc
python3 scripts/query_public_catalog.py shift --template four_crews_three_shifts --start 2027-01-05 --days 14
```

Standard library only. Same static JSON, useful as a connectivity and schema probe.

### Capability matrix

| | Biostat | Checklists | Writing | Journals | Shifts | Meta | Dx / DCA | Survival | Table 1 | Balance |
|---|---|---|---|---|---|---|---|---|---|---|
| Needs network | optional | optional | optional | optional | optional | optional | optional | optional | optional | optional |
| Needs API key | no | no | no | no | no | no | no | no | no | no |
| Deterministic dataset | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Produces files | code blocks | checklists | sentence drafts | shortlist tables | `.ics` | forest plot | ROC / DCA | KM curve | MD / LaTeX table | balance table |
| Handles user data | no | no | no | no | no | no | no | no | no | no |

### Discoverability keywords

`agent skills` · `clinical biostatistics` · `systematic review` · `screening` · `de-duplication` · `PRISMA 2020` · `PRISMA flow diagram` · `RoB 2` · `risk of bias` · `forest plot` · `funnel plot` · `Egger` · `HKSJ` · `meta-analysis` · `literature search` · `multi-source search` · `Europe PMC` · `OpenAlex` · `Crossref` · `ClinicalTrials.gov` · `citation verification` · `citation graph` · `open access full text` · `JATS XML` · `workbench` · `.jikeyan.json` · `save_doi` · `Academic BYOK` · `sample size` · `CONSORT` · `STROBE` · `PRISMA` · `STARD` · `TRIPOD` · `CARE` · `SCI writing` · `IMRaD` · `open access journals` · `no APC` · `shift roster` · `ics calendar` · `diagnostic accuracy` · `DeLong` · `decision curve` · `survival analysis` · `Kaplan-Meier` · `Cox regression` · `RMST` · `Table 1` · `baseline characteristics` · `propensity score` · `IPTW` · `covariate balance` · `SMD` · `Kish ESS` · `Table 2` · `logistic regression` · `modified Poisson` · `risk ratio` · `VIF` · `randomization` · `RCT` · `block randomization` · `stratified randomization` · `SHA-256` · `kappa` · `Gwet AC1` · `ICC` · `Bland-Altman` · `Lin CCC` · `Cronbach alpha` · `GRADE` · `summary of findings` · `certainty of evidence` · `NNT` · `absolute risk difference` · `multiple imputation` · `Rubin rules` · `Barnard-Rubin` · `FMI` · `tipping point` · `multiple testing` · `FDR` · `Bonferroni` · `Holm` · `Hochberg` · `Hommel` · `Sidak` · `Benjamini-Hochberg` · `group sequential` · `alpha spending` · `O'Brien-Fleming` · `Pocock` · `prediction model calibration` · `calibration slope` · `decision curve analysis` · `net benefit` · `NRI` · `IDI` · `Brier score` · `longitudinal data` · `linear mixed model` · `cluster randomised trial` · `design effect` · `dose-response` · `EC50` · `ED50` · `Hill curve` · `AFT` · `Weibull` · `parametric survival` · `interrupted time series` · `difference-in-differences` · `event study` · `nonparametric` · `Mann-Whitney` · `Hodges-Lehmann` · `Wilcoxon` · `Kruskal-Wallis` · `Fisher exact`
临床统计 · 样本量 · 报告规范 · 医学论文写作 · 开放获取期刊 · 多源文献检索 · 系统综述筛选 · 倒班日历
臨床統計 · サンプルサイズ · 医学論文 · オープンアクセス · シフト表
bioestadística clínica · tamaño de muestra · revistas de acceso abierto · planificación de turnos
klinische Biostatistik · Stichprobengröße · Open-Access-Zeitschriften · Schichtplan
임상통계 · 표본크기 · 오픈액세스 저널 · 교대근무 달력
biostatistique clinique · taille d'échantillon · revues en libre accès · planning de gardes
bioestatística clínica · tamanho da amostra · periódicos de acesso aberto · escala de turnos

### Boundaries

- Research and personal scheduling support. **Not a medical device, not clinical decision software.**
- **No** commercial citation-metric values, **no** journal quartile or tier rankings, **no** institutional endorsement claims.
- **No** circumvention of paid access; only open-access records and CC-licensed links, read through the Europe PMC open-access subset or an open licence.
- **No** diagnosis, treatment or prescribing advice.
- **No** patient data or identifiable health information; templates use `[placeholders]`.
- **No** salary, overtime or allowance arithmetic; nominal hours describe a pattern only.
- **No** fabricating a DOI, PMID, PMCID, NCT ID, count, reviewer or risk-of-bias judgement. A missing identifier stays missing and is reported as such.
- Reporting items are machine-friendly paraphrases; the EQUATOR Network page remains authoritative.
- Optional BYOK keys stay in the local process environment; key values and e-mail addresses are never returned, logged or transmitted.

### All repositories

| Repository | Role |
|---|---|
| [`jikeyan-scholar-workbench`](https://github.com/871922384/jikeyan-scholar-workbench) | Local-first workbench, local SQLite workspace, `.jikeyan.json` handoff, `v1.0.0` |
| [`jikeyan-research-mcp`](https://github.com/871922384/jikeyan-research-mcp) | 37 read-only MCP tools + 8 datasets, `v2.1.0` |
| [`dsh-jikeyan-scholar`](https://github.com/871922384/dsh-jikeyan-scholar) | DeepSeek Harness plugin, 12 native tools, `v1.0.0` |
| [`jikeyan-plugin-codex`](https://github.com/871922384/jikeyan-plugin-codex) | Codex / Claude Code / OpenClaw / A2A plugin, `v1.0.0` |
| [`dify-plugin-jikeyan-scholar`](https://github.com/871922384/dify-plugin-jikeyan-scholar) | Dify / Coze plugin with `.difypkg`, `v1.0.0` |
| [`jikeyan-ide-extensions`](https://github.com/871922384/jikeyan-ide-extensions) | Trae / WorkBuddy / Coder / VS Code / Open VSX / Cursor / Windsurf / Kiro pack, `v1.0.0` |
| [`open-biomedical-oa-journals`](https://github.com/871922384/open-biomedical-oa-journals) | 7,500 OA journal dataset |
| [`global-shift-calendars-2027-ics`](https://github.com/871922384/global-shift-calendars-2027-ics) | 2027 shift `.ics` for 12 countries |
| [`clinical-biostatistics-and-reporting-checklists`](https://github.com/871922384/clinical-biostatistics-and-reporting-checklists) | Biostatistics rules and reporting-standard datasets |
| [`jikeyan-open-api-sdk`](https://github.com/871922384/jikeyan-open-api-sdk) | Python + TypeScript/Node SDK and CLI for the public REST API |
| [`clinical-biostatistics-r-templates`](https://github.com/871922384/clinical-biostatistics-r-templates) | 16 R 4.x clinical biostatistics scripts with synthetic data |
| [`clinical-study-protocol-generator-cli`](https://github.com/871922384/clinical-study-protocol-generator-cli) | 10 protocol skeletons as a CLI |
| [`pubmed-mesh-clinical-queries-cli`](https://github.com/871922384/pubmed-mesh-clinical-queries-cli) | PubMed / Europe PMC query builder for ten designs |
| [`medical-systematic-review-prisma-cli`](https://github.com/871922384/medical-systematic-review-prisma-cli) | `prisma-review`: flow arithmetic, de-duplication, RoB 2 figures |
| [`medical-sample-size-calculator`](https://github.com/871922384/medical-sample-size-calculator) | 15 sample-size formulas, zero dependency |
| [`pubmed-doi-open-access-cli`](https://github.com/871922384/pubmed-doi-open-access-cli) | DOI/PMID/PMCID lookup, BibTeX/RIS, legal OA search |
| [`clinical-research-figure-templates`](https://github.com/871922384/clinical-research-figure-templates) | 12 publication-grade figure templates |
| [`meta-analysis-calculator-cli`](https://github.com/871922384/meta-analysis-calculator-cli) | `meta-calc`: meta-analysis, forest and funnel plots |
| [`diagnostic-test-accuracy-cli`](https://github.com/871922384/diagnostic-test-accuracy-cli) | `dta-calc`: 2×2 accuracy, DeLong ROC, DCA, calibration |
| [`survival-analysis-km-logrank-cli`](https://github.com/871922384/survival-analysis-km-logrank-cli) | `surv-calc`: KM, log-rank, Cox, C-index, RMST |
| [`clinical-table1-baseline-cli`](https://github.com/871922384/clinical-table1-baseline-cli) | `table1-calc`: baseline table in six formats |
| [`propensity-score-matching-cli`](https://github.com/871922384/propensity-score-matching-cli) | `psm-calc`: PSM, IPTW, balance diagnostics, Love plot |
| [`clinical-regression-models-cli`](https://github.com/871922384/clinical-regression-models-cli) | `regression-calc`: Table 2 regression, VIF, robust RR |
| [`clinical-trial-randomization-cli`](https://github.com/871922384/clinical-trial-randomization-cli) | `randomize-calc`: randomization with SHA-256 audit |
| [`clinical-agreement-reliability-cli`](https://github.com/871922384/clinical-agreement-reliability-cli) | `agreement-calc`: kappa, Gwet AC1, ICC, Bland-Altman |
| [`clinical-evidence-grading-grade-cli`](https://github.com/871922384/clinical-evidence-grading-grade-cli) | `grade-calc`: GRADE, SoF, Altman NNT intervals |
| [`missing-data-rubins-rules-cli`](https://github.com/871922384/missing-data-rubins-rules-cli) | `rubin-calc`: Rubin pooling, FMI, tipping point |
| [`clinical-multiple-testing-fdr-cli`](https://github.com/871922384/clinical-multiple-testing-fdr-cli) | `mt-calc`: seven p-value adjustments, group-sequential boundaries |
| [`clinical-competing-risks-cif-cli`](https://github.com/871922384/clinical-competing-risks-cif-cli) | `cif-calc`: Aalen-Johansen CIF, Gray test, Fine-Gray |
| [`clinical-network-meta-analysis-cli`](https://github.com/871922384/clinical-network-meta-analysis-cli) | `nma-calc`: Rücker NMA, P-scores, league table |
| [`clinical-prediction-model-calibration-cli`](https://github.com/871922384/clinical-prediction-model-calibration-cli) | `clinical-predcal`: calibration, DCA, NRI/IDI, DeLong AUC |
| [`clinical-longitudinal-lmm-cli`](https://github.com/871922384/clinical-longitudinal-lmm-cli) | `clinical-lmm`: random-intercept LMM, ICC(1), cluster-RCT power |
| [`clinical-dose-response-curves-cli`](https://github.com/871922384/clinical-dose-response-curves-cli) | `clinical-dr`: 4PL/5PL, ED50 Fieller, Bliss/HSA/Loewe |
| [`clinical-parametric-survival-aft-cli`](https://github.com/871922384/clinical-parametric-survival-aft-cli) | `clinical-aft`: five-distribution AFT, AIC/BIC, RMST, HTA |
| [`clinical-quasi-experimental-its-did-cli`](https://github.com/871922384/clinical-quasi-experimental-its-did-cli) | `clinical-its-did`: ITS/CITS, DiD, event study |
| [`clinical-nonparametric-exact-tests-cli`](https://github.com/871922384/clinical-nonparametric-exact-tests-cli) | `clinical-nonparam`: rank tests, HL interval, Dunn, Fisher |
| [`jikeyan-agent-skills`](https://github.com/871922384/jikeyan-agent-skills) | This repository: 28 cross-platform Agent Skills |
| [`awesome-free-clinical-research-tools`](https://github.com/871922384/awesome-free-clinical-research-tools) | Annotated directory of free clinical research tools |
| [`awesome-shift-work-schedules-and-ics-templates`](https://github.com/871922384/awesome-shift-work-schedules-and-ics-templates) | Annotated shift and `.ics` template directory |
| [`clinical-research-and-shift-templates`](https://github.com/871922384/clinical-research-and-shift-templates) | Downloadable research and shift templates |
| [`871922384`](https://github.com/871922384/871922384) | GitHub profile hub listing every ecosystem repository and site |

### All skill files

| Skill | File |
|---|---|
| `clinical-biostatistics-selector` | [skills/clinical-biostatistics-selector/SKILL.md](skills/clinical-biostatistics-selector/SKILL.md) |
| `clinical-reporting-checklists` | [skills/clinical-reporting-checklists/SKILL.md](skills/clinical-reporting-checklists/SKILL.md) |
| `sci-medical-writing-phrasebank` | [skills/sci-medical-writing-phrasebank/SKILL.md](skills/sci-medical-writing-phrasebank/SKILL.md) |
| `open-medical-journal-finder` | [skills/open-medical-journal-finder/SKILL.md](skills/open-medical-journal-finder/SKILL.md) |
| `shift-work-ics-planner` | [skills/shift-work-ics-planner/SKILL.md](skills/shift-work-ics-planner/SKILL.md) |
| `clinical-meta-analysis` | [skills/clinical-meta-analysis/SKILL.md](skills/clinical-meta-analysis/SKILL.md) |
| `diagnostic-accuracy-and-dca` | [skills/diagnostic-accuracy-and-dca/SKILL.md](skills/diagnostic-accuracy-and-dca/SKILL.md) |
| `clinical-survival-analysis` | [skills/clinical-survival-analysis/SKILL.md](skills/clinical-survival-analysis/SKILL.md) |
| `clinical-table1-generator` | [skills/clinical-table1-generator/SKILL.md](skills/clinical-table1-generator/SKILL.md) |
| `propensity-score-matching-iptw` | [skills/propensity-score-matching-iptw/SKILL.md](skills/propensity-score-matching-iptw/SKILL.md) |
| `clinical-regression-table2` | [skills/clinical-regression-table2/SKILL.md](skills/clinical-regression-table2/SKILL.md) |
| `clinical-agreement-and-randomization` | [skills/clinical-agreement-and-randomization/SKILL.md](skills/clinical-agreement-and-randomization/SKILL.md) |
| `clinical-grade-sof` | [skills/clinical-grade-sof/SKILL.md](skills/clinical-grade-sof/SKILL.md) |
| `missing-data-rubins-rules` | [skills/missing-data-rubins-rules/SKILL.md](skills/missing-data-rubins-rules/SKILL.md) |
| `multiple-testing-and-group-sequential` | [skills/multiple-testing-and-group-sequential/SKILL.md](skills/multiple-testing-and-group-sequential/SKILL.md) |
| `clinical-competing-risks-cif` | [skills/clinical-competing-risks-cif/SKILL.md](skills/clinical-competing-risks-cif/SKILL.md) |
| `clinical-network-meta-analysis` | [skills/clinical-network-meta-analysis/SKILL.md](skills/clinical-network-meta-analysis/SKILL.md) |
| `pubmed-clinical-queries` | [skills/pubmed-clinical-queries/SKILL.md](skills/pubmed-clinical-queries/SKILL.md) |
| `prisma-2020-systematic-review` | [skills/prisma-2020-systematic-review/SKILL.md](skills/prisma-2020-systematic-review/SKILL.md) |
| `jikeyan-open-research-api` | [skills/jikeyan-open-research-api/SKILL.md](skills/jikeyan-open-research-api/SKILL.md) |
| `clinical-prediction-calibration-dca` | [skills/clinical-prediction-calibration-dca/SKILL.md](skills/clinical-prediction-calibration-dca/SKILL.md) |
| `clinical-longitudinal-lmm-cluster-rct` | [skills/clinical-longitudinal-lmm-cluster-rct/SKILL.md](skills/clinical-longitudinal-lmm-cluster-rct/SKILL.md) |
| `clinical-dose-response-curves` | [skills/clinical-dose-response-curves/SKILL.md](skills/clinical-dose-response-curves/SKILL.md) |
| `clinical-parametric-survival-aft` | [skills/clinical-parametric-survival-aft/SKILL.md](skills/clinical-parametric-survival-aft/SKILL.md) |
| `clinical-quasi-experimental-its-did` | [skills/clinical-quasi-experimental-its-did/SKILL.md](skills/clinical-quasi-experimental-its-did/SKILL.md) |
| `clinical-nonparametric-exact-tests` | [skills/clinical-nonparametric-exact-tests/SKILL.md](skills/clinical-nonparametric-exact-tests/SKILL.md) |
| `jikeyan-scholar-workbench-workflow` | [skills/jikeyan-scholar-workbench-workflow/SKILL.md](skills/jikeyan-scholar-workbench-workflow/SKILL.md) |
| `jikeyan-systematic-review-screening` | [skills/jikeyan-systematic-review-screening/SKILL.md](skills/jikeyan-systematic-review-screening/SKILL.md) |

### Development

```bash
python3 -m unittest discover -s tests -v      # frontmatter, manifests, URLs, compliance
python3 scripts/compliance_scan.py            # red-line scan, exit 0 required
```

The test suite is offline by default. Set `JK_LIVE=1` to additionally re-check every endpoint over the network.

### Licence

MIT for code and documentation. Datasets are CC-BY-4.0 — keep the attribution line when redistributing. See [LICENSE](LICENSE).

---

## 中文说明

### 这是什么

28 个标准 Agent Skill 目录。每个目录内含 `SKILL.md`（YAML frontmatter + 触发条件 + 工作流 + 引用规范 + 合规边界），Agent 读到就会用。

底层是两套东西：**`jikeyan-research-mcp` v2.1.0**（stdio MCP 服务，37 个只读工具，默认零鉴权，可选本地 Academic BYOK 提速）和**零鉴权公开 JSON / REST API**（一次 `GET` 即可，无需注册）。统计与综述技能另有零依赖 Python CLI 兜底；文献工作流则把结果交给浏览器本地运行的 Global Workbench。

### 六个旗舰仓库

| 仓库 | 版本 | 作用 |
|---|---|---|
| [`jikeyan-scholar-workbench`](https://github.com/871922384/jikeyan-scholar-workbench) | `v1.0.0` | 本地优先的科研工作台：多源检索、合法 OA 全文切片、引文图谱、引文核验、本地 SQLite 工作区、`.jikeyan.json` 导入导出 |
| [`jikeyan-research-mcp`](https://github.com/871922384/jikeyan-research-mcp) | `v2.1.0` | 37 个只读 MCP 工具，默认零鉴权，可选本地 Academic BYOK |
| [`dsh-jikeyan-scholar`](https://github.com/871922384/dsh-jikeyan-scholar) | `v1.0.0` | DeepSeek Harness 插件，12 个原生零鉴权工具 |
| [`jikeyan-plugin-codex`](https://github.com/871922384/jikeyan-plugin-codex) | `v1.0.0` | Codex / Claude Code / OpenClaw / A2A 多运行时插件 |
| [`dify-plugin-jikeyan-scholar`](https://github.com/871922384/dify-plugin-jikeyan-scholar) | `v1.0.0` | Dify / Coze / Custom GPT 插件，含 `.difypkg` |
| [`jikeyan-ide-extensions`](https://github.com/871922384/jikeyan-ide-extensions) | `v1.0.0` | Trae / WorkBuddy / Coder / VS Code / Open VSX / Cursor / Windsurf / Kiro 扩展包 |
| **Global Workbench（线上）** | — | <https://global.jikeyan.cn/en/workbench/>：八面板在浏览器本地运行，无需账号 |

### 安装

```bash
# 通用：任何支持 Agent Skills 规范的运行环境
npx skills add 871922384/jikeyan-agent-skills
```

**Claude Code**（原生插件市场）

```text
/plugin marketplace add 871922384/jikeyan-agent-skills
/plugin install jikeyan-agent-skills@jikeyan-agent-skills
```

**Codex / Cursor / OpenClaw / DeepSeek Harness / Antigravity**

优先安装上表对应的 harness 插件，或直接复制目录：

```bash
git clone https://github.com/871922384/jikeyan-agent-skills.git
cp -R jikeyan-agent-skills/skills/* <你的 agent 的 skills 目录>/
```

各版本目录名略有差异（常见为 `~/.cursor/skills`、`~/.codex/skills`、`~/.openclaw/skills`，或工作区内的 `.agent/skills`）。以你的 agent 文档给出的路径为准；也可以直接把 `skills/` 软链进去。

**Dify / Coze**：安装 [`dify-plugin-jikeyan-scholar`](https://github.com/871922384/dify-plugin-jikeyan-scholar)，导入打包好的 `.difypkg`。

### 28 个技能

| 技能 | 解决什么 | 主要工具 |
|---|---|---|
| [`clinical-biostatistics-selector`](skills/clinical-biostatistics-selector/SKILL.md) | 结局类型 → 检验方法、效应量、假设、R/Python 代码；样本量与脱落膨胀 | `recommend_clinical_stat` · `calculate_sample_size` |
| [`clinical-reporting-checklists`](skills/clinical-reporting-checklists/SKILL.md) | CONSORT/STROBE/PRISMA/STARD/TRIPOD/CARE 共 204 条逐条自查；8 类研究方案骨架 | `reporting_checklist` · `design_clinical_study_protocol` |
| [`sci-medical-writing-phrasebank`](skills/sci-medical-writing-phrasebank/SKILL.md) | 128 条中英双语 IMRaD 句型 + 120 条统计术语核校（定义/公式/审稿坑） | `search_sci_phrasebank` · `lookup_clinical_glossary` |
| [`open-medical-journal-finder`](skills/open-medical-journal-finder/SKILL.md) | 7,500 本 DOAJ+OpenAlex OA 期刊检索、1,582 本免 APC 筛选、41 学科路由 | `search_oa_medical_journals` · `lookup_doi_pmid` · `search_open_access` |
| [`shift-work-ics-planner`](skills/shift-work-ics-planner/SKILL.md) | 21 套班制 × 12 国 2027 节假日 → `.ics`；24 类倒班职业指南 | `generate_shift_cycle` · `get_2027_holiday_shift_calendar` |
| [`clinical-meta-analysis`](skills/clinical-meta-analysis/SKILL.md) | OR/RR/RD/MD/Hedges' g/HR 合并；DL/FE/MH；Q/I²/τ²、Egger、PRISMA | `run_meta_analysis` · `meta-analysis-calculator-cli` |
| [`diagnostic-accuracy-and-dca`](skills/diagnostic-accuracy-and-dca/SKILL.md) | 2×2 Clopper-Pearson/Wilson CI、DeLong 配对 ROC、Vickers DCA、Brier 校准、STARD/TRIPOD | `evaluate_diagnostic_accuracy` · `diagnostic-test-accuracy-cli` |
| [`clinical-survival-analysis`](skills/clinical-survival-analysis/SKILL.md) | KM Greenwood log-log CI、Log-Rank/Breslow/Tarone-Ware、Cox 与 Harrell's C、RMST/ΔRMST | `calculate_survival_km_logrank` · `survival-analysis-km-logrank-cli` |
| [`clinical-table1-generator`](skills/clinical-table1-generator/SKILL.md) | 基线表 Mean±SD / Median [Q1,Q3]（R type-7）、Welch t/ANOVA/Mann-Whitney/Kruskal-Wallis、χ²/精确 Fisher、缺失计数、SMD、Markdown + LaTeX booktabs | `generate_clinical_table1` · `clinical-table1-baseline-cli` |
| [`propensity-score-matching-iptw`](skills/propensity-score-matching-iptw/SKILL.md) | PSM/IPTW 协变量平衡：处理组/对照组均值与 SD、SMD、方差比、|SMD| 阈值判定、Kish ESS、加权前后对比 | `evaluate_covariate_balance_psm` · `propensity-score-matching-cli` |
| [`clinical-regression-table2`](skills/clinical-regression-table2/SKILL.md) | Table 2 多因素回归：OLS（β、SE、95% CI、t、p、R²、Adj-R²、F、VIF）、Logistic（OR、Wald z/p、AIC、LRT、Nagelkerke R²、AUC）、Zou 2004 改良 Poisson + HC1 稳健 RR；Markdown / LaTeX booktabs | `run_clinical_regression` · `clinical-regression-models-cli` |
| [`clinical-agreement-and-randomization`](skills/clinical-agreement-and-randomization/SKILL.md) | 可复现 RCT 随机化（简单/区组/分层区组、SHA-256 审计摘要、CONSORT 草稿）+ 一致性与信度（Cohen/加权 κ、Gwet AC1、6 型 ICC、Bland-Altman + Lin CCC、Cronbach α + Feldt CI） | `generate_rct_randomization` · `evaluate_agreement_reliability` · `clinical-trial-randomization-cli` · `clinical-agreement-reliability-cli` |
| [`clinical-grade-sof`](skills/clinical-grade-sof/SKILL.md) | GRADE 证据分级与 SoF：OR/RR/HR → 每千人假定/对应风险、ARD、Altman 1998 NNTB/NNTH 区间、5 项降级 + 3 项升级、Markdown/LaTeX 证据概要表 | `grade_evidence_sof` · `clinical-evidence-grading-grade-cli` |
| [`missing-data-rubins-rules`](skills/missing-data-rubins-rules/SKILL.md) | 多重插补 Rubin 合并：Rubin 1987 + Barnard-Rubin 1999 df、RIV/λ/FMI、t 区间与 p 值、二元 tipping-point 5×5 敏感性网格 | `pool_multiple_imputation_rubin` · `missing-data-rubins-rules-cli` |
| [`multiple-testing-and-group-sequential`](skills/multiple-testing-and-group-sequential/SKILL.md) | 多重检验与成组序贯：7 法 p 值校正（与 R `stats::p.adjust()` 逐位对齐）、O'Brien-Fleming/Pocock/HSD α 消耗、累计 α 与名义边界 | `adjust_multiple_testing_fdr` · `clinical-multiple-testing-fdr-cli` |
| [`clinical-competing-risks-cif`](skills/clinical-competing-risks-cif/SKILL.md) | 竞争风险：Aalen-Johansen CIF、Aalen 影响函数 SE 与 log-log 95% CI、landmark 1−KM 高估偏倚、CIF 分割恒等式、Gray 1988 K 组检验 | `analyze_competing_risks_cif` · `clinical-competing-risks-cif-cli` |
| [`clinical-network-meta-analysis`](skills/clinical-network-meta-analysis/SKILL.md) | 网状 Meta：Rücker 2012 图论实现、多臂试验伪逆降权、FE/广义 DL τ²、Q 分解、全两两 League Table、P-score 排序、节点拆分 | `run_network_meta_analysis` · `clinical-network-meta-analysis-cli` |
| [`pubmed-clinical-queries`](skills/pubmed-clinical-queries/SKILL.md) | 10 大研究设计 PubMed / Europe PMC 平衡布尔检索式、PICO 组合、broad/narrow 预设、PRISMA-S 记录表、MeSH 概念核校 | `build_pubmed_clinical_query` · `pubmed-mesh-clinical-queries-cli` |
| [`prisma-2020-systematic-review`](skills/prisma-2020-systematic-review/SKILL.md) | PRISMA 2020 三阶段守恒流程图 SVG、RIS/BibTeX/CSV 三级去重、Cochrane RoB 2 交通灯与加权汇总图、27 项清单 | `generate_prisma_2020_flow` · `medical-systematic-review-prisma-cli` |
| [`jikeyan-open-research-api`](skills/jikeyan-open-research-api/SKILL.md) | 免鉴权直调 `global.jikeyan.cn/api/v1/*`：75 万篇 OA 文献与 `.bib`/`.ris`、30,956 条 MeSH、27,063 本 OA 期刊、样本量/2×2/GRADE 计算器；Python + Node SDK | `search_open_access` · `lookup_doi_pmid` · `jikeyan-open-api-sdk` · `clinical-biostatistics-r-templates` |
| [`clinical-prediction-calibration-dca`](skills/clinical-prediction-calibration-dca/SKILL.md) | 二分类预测模型验证：CITL、Cox 校准斜率、O/E、Brier/缩放 Brier（IPA）、ICI/E50/E90、Spiegelhalter z、Hosmer-Lemeshow、DeLong AUC、Vickers 决策曲线、Pencina NRI/IDI | `evaluate_model_calibration` · `clinical-predcal` |
| [`clinical-longitudinal-lmm-cluster-rct`](skills/clinical-longitudinal-lmm-cluster-rct/SKILL.md) | 随机截距 LMM（ML/REML、Satterthwaite df、LRT vs OLS）、ICC(1) 与 Searle n0 精确 CI、DEFF/Eldridge 不等簇设计效应、整群 RCT 功效与簇数、RM-ANOVA GG/HF 球形校正 | `calculate_cluster_rct_icc` · `clinical-lmm` |
| [`clinical-dose-response-curves`](skills/clinical-dose-response-curves/SKILL.md) | 4PL/Hill 与 5PL 曲线、probit/logit ED50 + Fieller 95% 区间、EC10-90、Michaelis-Menten Vmax/Km、Bliss/HSA/Loewe 联合用药协同与 CI | `clinical-dr` |
| [`clinical-parametric-survival-aft`](skills/clinical-parametric-survival-aft/SKILL.md) | Weibull/指数/对数正态/Log-Logistic/Gompertz 精确 MLE、AFT 时间比、AIC/AICc/BIC 选型、landmark 生存、RMST/ΔRMST、HTA 生存外推 | `calculate_survival_km_logrank` · `clinical-aft` |
| [`clinical-quasi-experimental-its-did`](skills/clinical-quasi-experimental-its-did/SKILL.md) | 中断时间序列（OLS/Newey-West HAC/AR(1) GLS）、对照 ITS、TWFE 双重差分 + CR1 聚类稳健标准误、事件研究平行趋势检验与联合 Wald 检验 | `run_interrupted_time_series` · `clinical-its-did` |
| [`clinical-nonparametric-exact-tests`](skills/clinical-nonparametric-exact-tests/SKILL.md) | Mann-Whitney + Hodges-Lehmann 95% CI + Cliff's delta、配对 Wilcoxon、Kruskal-Wallis + Dunn、Friedman、Fisher 2×2/R×C、Cochran-Armitage 趋势、Cochran's Q | `run_nonparametric_clinical_test` · `clinical-nonparam` |
| [`jikeyan-scholar-workbench-workflow`](skills/jikeyan-scholar-workbench-workflow/SKILL.md) | 本地优先多源文献工作流：Europe PMC + OpenAlex + Crossref + ClinicalTrials.gov v2 检索（可选 Semantic Scholar / Unpaywall 本地 BYOK）、DOI 与标题去重、合法 OA JATS 分节阅读、引文图谱、零幻觉引文核验、`.jikeyan.json` / `?save_doi=` 交接 Workbench | `search_multi_source_literature` · `read_oa_paper_fulltext_slice` · `explore_citation_graph` · `verify_and_auto_cite` · `search_clinical_trials_gov` · `jikeyan-workbench` |
| [`jikeyan-systematic-review-screening`](skills/jikeyan-systematic-review-screening/SKILL.md) | 浏览器本地多库去重 + 双人标题摘要筛选、PRISMA 2020 四重守恒流程图、Cochrane RoB 2 交通灯与加权汇总、Meta 分析森林图 + I²/τ² + 预测区间 + 漏斗图 + Egger | `generate_prisma_2020_flow` · `build_pubmed_clinical_query` · `prisma-review` · `meta-calc` |

### Workbench 交接

文献技能把结果交给浏览器工作台，两种交接都不上传数据：

- **`.jikeyan.json`**：本地 CLI 导出的可读、无损工程文件，可在 Global Workbench 直接导入，继续保留已存文献、笔记与清单进度。
- **`?save_doi=` 深链**：单篇文献的静态保存链接，参数为 `save_doi`、`save_title`、`save_year`、`save_journal`、`save_url`、`save_pmid`、`save_pmcid`。

```bash
jikeyan-workbench workspace create "ARDS 综述"
jikeyan-workbench workspace save 1 --doi 10.1186/s13054-020-03322-5 --note "核对 Methods"
jikeyan-workbench workspace export 1 --out ards.jikeyan.json
```

线上 Workbench <https://global.jikeyan.cn/en/workbench/> 把工程、已存文献、笔记与清单进度保存在浏览器本地；本地 CLI 保存在 SQLite。无需账号、不上传、无遥测。

### 可选 Academic BYOK

**不配置任何变量时，37 个工具全部零鉴权可用。** 需要更高吞吐或更多增强时，可在本地环境变量中开启七个可选渠道：

| 变量 | 作用 |
|---|---|
| `OPENALEX_API_KEY` | 提高 OpenAlex 速率上限 |
| `OPENALEX_MAILTO` | 进入 OpenAlex polite pool |
| `NCBI_API_KEY`、`NCBI_EMAIL` | 提高 NCBI 速率上限 |
| `SEMANTIC_SCHOLAR_API_KEY` | 增加 Semantic Scholar 第五路检索与 TLDR/被引增强 |
| `UNPAYWALL_EMAIL` | Unpaywall v2 合法 OA 链接解析 |
| `CROSSREF_MAILTO` | 进入 Crossref polite pool |

密钥只从本地进程环境读取，不落盘、不写日志、不回显、不上传极科研服务器；诊断工具 `get_academic_byok_status` 只返回布尔 `configured` 标志与各渠道官方免费注册链接。

### 接入 MCP（可选但推荐）

技能会优先调用 MCP 工具；没有 MCP 时自动回退到公开 JSON。

```json
{
  "mcpServers": {
    "jikeyan-research-mcp": {
      "command": "npx",
      "args": ["-y", "github:871922384/jikeyan-research-mcp"]
    }
  }
}
```

不需要任何 `env`、token 或 cookie。服务只读，不发遥测。

### 没有 MCP 也能用

```bash
python3 scripts/query_public_catalog.py check          # 14 个端点逐个实测 HTTP 状态
python3 scripts/query_public_catalog.py stat --outcome binary --groups 2 --design independent
python3 scripts/query_public_catalog.py checklist --standard CONSORT --section Methods
python3 scripts/query_public_catalog.py journals --subject cardiology --no-apc
python3 scripts/query_public_catalog.py glossary --query "hazard ratio"
python3 scripts/query_public_catalog.py shift --template four_crews_three_shifts --start 2027-01-05 --days 14
```

脚本只用 Python 标准库，读的是同一批静态 JSON，可当连通性和字段结构的自检工具。

### 数据来源

| 数据 | URL |
|---|---|
| 生统决策树 · 49 条 | <https://global.jikeyan.cn/api/catalog/biostatistics.json> |
| 报告规范 · 204 条 | <https://global.jikeyan.cn/api/catalog/checklists.json> |
| 句型库 · 128 条 | <https://global.jikeyan.cn/api/catalog/phrasebank.json> |
| 术语表 · 120 条 | <https://global.jikeyan.cn/api/catalog/glossary.json> |
| OA 期刊检索 · 7,500 本 | <https://global.jikeyan.cn/api/catalog/oa-journals-search.json> |
| 班次模板 · 21 套 | <https://jipaiban.junshian.cn/catalog/shift-templates.json> |
| 开放研究 REST API | <https://global.jikeyan.cn/api/v1/openapi.json> |
| MCP 发现清单 | <https://global.jikeyan.cn/.well-known/mcp.json> |
| 全量目录说明 | <https://global.jikeyan.cn/llms-full.txt> |

### 边界（请先读）

- 面向科研与个人排班，**不是医疗器械，也不是临床决策软件**。
- **不提供**商业影响因子数值、期刊分区或分区排名、任何机构的官方背书。
- **不提供**付费内容绕过；期刊技能只索引开放获取记录与 CC 许可链接，全文只读 Europe PMC 开放获取子集或开放许可版本。
- **不提供**医疗诊断、治疗或用药建议。
- **不接触**患者数据与可识别健康信息；模板一律用 `[占位符]`。
- **不做**工资、加班费、夜班津贴核算；班次名义工时只是排班模式的描述。
- **不编造** DOI、PMID、PMCID、NCT 号、计数、审稿人或偏倚风险判断；缺失的标识就报缺失。
- 报告规范条目为机器友好改写，权威表述以 EQUATOR Network 原页为准。
- 可选 BYOK 密钥只留在本地进程环境，密钥值与邮箱不返回、不记录、不上传。

### 生态

除上表六个旗舰仓库外，本生态还包含统计 CLI、数据集与工具目录等共近 40 个公开仓库，完整清单见英文 [All repositories](#all-repositories) 一节，以及 GitHub Profile 总控页 <https://github.com/871922384/871922384>。
