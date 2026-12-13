# jikeyan-agent-skills

**26 open-source Agent Skills for clinical research and shift scheduling.** One line installs them into any agent that reads `SKILL.md` — Claude Code, Cursor, Codex, OpenCode, Windsurf, OpenClaw, Antigravity and friends. The v1.7.0 set adds prediction-model calibration with decision curves and NRI/IDI, longitudinal LMM and cluster-RCT design, dose-response curve fitting, parametric survival / AFT extrapolation, interrupted time series and difference-in-differences, and nonparametric exact tests, on top of the ten-design PubMed / Europe PMC query builder with PRISMA-S records, PRISMA 2020 flow and RoB 2 deliverables, the zero-auth open research REST API skill, Aalen-Johansen competing-risks CIF, Rücker (2012) network meta-analysis, GRADE summary-of-findings, Rubin / Barnard-Rubin multiple-imputation pooling, seven-method p-value adjustment with group-sequential alpha spending, Table 1, Table 2, propensity-score balance, meta-analysis, diagnostic accuracy, survival analysis, agreement / reliability and reproducible randomization.

```bash
npx skills add 871922384/jikeyan-agent-skills
```

[简体中文](#中文说明) · [English](#english)

| | |
|---|---|
| **Skills** | 26 |
| **Release** | `v1.7.0` |
| **Live URLs** | 20,431,056 indexable URLs across the public sites |
| **Data records** | 49 statistical rules · 204 checklist items · 128 sentence patterns · 120 glossary terms · 7,500 journals · 21 shift templates · 141 holidays |
| **MCP tools** | 31 read-only tools, zero authentication |
| **Authentication** | none — no key, no account, no telemetry |
| **Transport** | MCP over stdio, or a plain `GET` to static JSON |
| **Licence** | MIT (code) · CC-BY-4.0 (datasets) |

---

## 中文说明

### 这是什么

一套面向临床科研与排班场景的开源 Agent Skills。每个技能都是一个标准目录，内含 `SKILL.md`（YAML frontmatter + 触发条件 + 工作流 + 引用规范 + 合规边界），Agent 读到就会用。

底层是两套东西：**`jikeyan-research-mcp`**（stdio MCP 服务，31 个只读工具，零鉴权，v1.9.0）和**零鉴权公开 JSON / REST API**（一次 `GET` 即可，无需注册）。统计技能另有零依赖 Python CLI 兜底。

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

**Cursor / Codex / OpenClaw / Antigravity**

```bash
git clone https://github.com/871922384/jikeyan-agent-skills.git
cp -R jikeyan-agent-skills/skills/* <你的 agent 的 skills 目录>/
```

各版本目录名略有差异（常见为 `~/.cursor/skills`、`~/.codex/skills`、`~/.openclaw/skills`，或工作区内的 `.agent/skills`）。以你的 agent 文档给出的路径为准；也可以直接把 `skills/` 软链进去。

### 26 个技能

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

### 接入 MCP（可选但推荐）

技能会优先调用 MCP 工具；没有 MCP 时自动回退到公开 JSON。

```json
{
  "mcpServers": {
    "jikeyan-research-mcp": {
      "command": "npx",
      "args": ["-y", "jikeyan-research-mcp"]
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
| MCP 发现清单 | <https://global.jikeyan.cn/.well-known/mcp.json> |
| 全量目录说明 | <https://global.jikeyan.cn/llms-full.txt> |

### 边界（请先读）

- 面向科研与个人排班，**不是医疗器械，也不是临床决策软件**。
- **不提供**商业影响因子数值、期刊分区或分区排名、任何机构的官方背书。
- **不提供**付费内容绕过；期刊技能只索引开放获取记录与 CC 许可链接。
- **不提供**医疗诊断、治疗或用药建议。
- **不接触**患者数据与可识别健康信息；模板一律用 `[占位符]`。
- **不做**工资、加班费、夜班津贴核算；班次名义工时只是排班模式的描述。
- 报告规范条目为机器友好改写，权威表述以 EQUATOR Network 原页为准。

### 生态

| 仓库 | 作用 |
|---|---|
| [`jikeyan-research-mcp`](https://github.com/871922384/jikeyan-research-mcp) | 31 个只读工具 + 8 数据集，`v1.9.0` |
| [`open-biomedical-oa-journals`](https://github.com/871922384/open-biomedical-oa-journals) | 7,500 本 OA 期刊数据集 |
| [`global-shift-calendars-2027-ics`](https://github.com/871922384/global-shift-calendars-2027-ics) | 12 国 2027 排班 `.ics` |
| [`clinical-biostatistics-and-reporting-checklists`](https://github.com/871922384/clinical-biostatistics-and-reporting-checklists) | 生统规则与报告规范数据集 |
| [`jikeyan-open-api-sdk`](https://github.com/871922384/jikeyan-open-api-sdk) | 公开 REST API 的 Python + TypeScript/Node SDK 与 CLI |
| [`clinical-biostatistics-r-templates`](https://github.com/871922384/clinical-biostatistics-r-templates) | 16 个 R 4.x 临床生统脚本与合成数据 |
| [`clinical-study-protocol-generator-cli`](https://github.com/871922384/clinical-study-protocol-generator-cli) | 10 类研究方案骨架 CLI |
| [`pubmed-mesh-clinical-queries-cli`](https://github.com/871922384/pubmed-mesh-clinical-queries-cli) | 10 大设计 PubMed / Europe PMC 检索式 CLI |
| [`medical-systematic-review-prisma-cli`](https://github.com/871922384/medical-systematic-review-prisma-cli) | PRISMA 2020 流程图、去重与 RoB 2 CLI |
| [`medical-sample-size-calculator`](https://github.com/871922384/medical-sample-size-calculator) | 15 个样本量公式的零依赖 Python 包与 CLI |
| [`pubmed-doi-open-access-cli`](https://github.com/871922384/pubmed-doi-open-access-cli) | DOI/PMID/PMCID 互查、BibTeX/RIS 与合法 OA 检索 |
| [`clinical-research-figure-templates`](https://github.com/871922384/clinical-research-figure-templates) | 12 类出版级图表模板（Python SVG / R / matplotlib） |
| [`meta-analysis-calculator-cli`](https://github.com/871922384/meta-analysis-calculator-cli) | `meta-calc`：Meta 分析、森林图与漏斗图 |
| [`diagnostic-test-accuracy-cli`](https://github.com/871922384/diagnostic-test-accuracy-cli) | `dta-calc`：2×2 准确性、DeLong ROC、DCA、校准 |
| [`survival-analysis-km-logrank-cli`](https://github.com/871922384/survival-analysis-km-logrank-cli) | `surv-calc`：KM、log-rank、Cox、C-index、RMST |
| [`clinical-table1-baseline-cli`](https://github.com/871922384/clinical-table1-baseline-cli) | `table1-calc`：基线表六种导出（MD/LaTeX/HTML/CSV/JSON/SVG） |
| [`propensity-score-matching-cli`](https://github.com/871922384/propensity-score-matching-cli) | `psm-calc`：PSM、IPTW、平衡诊断、Love 图 |
| [`clinical-regression-models-cli`](https://github.com/871922384/clinical-regression-models-cli) | `regression-calc`：Table 2 回归、VIF、稳健 RR、Markdown/LaTeX/HTML/SVG |
| [`clinical-trial-randomization-cli`](https://github.com/871922384/clinical-trial-randomization-cli) | `randomize-calc`：简单/区组/分层随机化、SHA-256 审计、平衡图 |
| [`clinical-agreement-reliability-cli`](https://github.com/871922384/clinical-agreement-reliability-cli) | `agreement-calc`：κ、Gwet AC1、6 型 ICC、Bland-Altman、Cronbach α |
| [`clinical-evidence-grading-grade-cli`](https://github.com/871922384/clinical-evidence-grading-grade-cli) | `grade-calc`：GRADE 证据分级、SoF、Altman NNT 区间 |
| [`missing-data-rubins-rules-cli`](https://github.com/871922384/missing-data-rubins-rules-cli) | `rubin-calc`：Rubin/Barnard-Rubin 合并、FMI、tipping point |
| [`clinical-multiple-testing-fdr-cli`](https://github.com/871922384/clinical-multiple-testing-fdr-cli) | `mt-calc`：7 法 p 值校正、成组序贯 α 消耗与边界 |
| [`clinical-competing-risks-cif-cli`](https://github.com/871922384/clinical-competing-risks-cif-cli) | `cif-calc`：Aalen-Johansen CIF、Gray 检验、cause-specific Cox、Fine-Gray |
| [`clinical-network-meta-analysis-cli`](https://github.com/871922384/clinical-network-meta-analysis-cli) | `nma-calc`：Rücker 2012 网状 Meta、P-score、League Table、节点拆分 |
| [`clinical-prediction-model-calibration-cli`](https://github.com/871922384/clinical-prediction-model-calibration-cli) | `clinical-predcal`：校准、DCA、NRI/IDI、DeLong AUC、TRIPOD+AI |
| [`clinical-longitudinal-lmm-cli`](https://github.com/871922384/clinical-longitudinal-lmm-cli) | `clinical-lmm`：随机截距 LMM、ICC(1)、整群 RCT 功效、RM-ANOVA |
| [`clinical-dose-response-curves-cli`](https://github.com/871922384/clinical-dose-response-curves-cli) | `clinical-dr`：4PL/5PL、ED50 Fieller、米氏方程、Bliss/HSA/Loewe |
| [`clinical-parametric-survival-aft-cli`](https://github.com/871922384/clinical-parametric-survival-aft-cli) | `clinical-aft`：五分布 AFT、AIC/BIC 选型、RMST、HTA 外推 |
| [`clinical-quasi-experimental-its-did-cli`](https://github.com/871922384/clinical-quasi-experimental-its-did-cli) | `clinical-its-did`：ITS/CITS、DiD、事件研究与平行趋势 |
| [`clinical-nonparametric-exact-tests-cli`](https://github.com/871922384/clinical-nonparametric-exact-tests-cli) | `clinical-nonparam`：秩和、HL 区间、Dunn/Friedman、Fisher、Cochran-Armitage |
| [`jikeyan-agent-skills`](https://github.com/871922384/jikeyan-agent-skills) | 本仓库：26 个跨平台 Agent Skills |
| [`awesome-free-clinical-research-tools`](https://github.com/871922384/awesome-free-clinical-research-tools) | 临床科研免费工具注解目录 |
| [`awesome-shift-work-schedules-and-ics-templates`](https://github.com/871922384/awesome-shift-work-schedules-and-ics-templates) | 倒班与 `.ics` 模板注解目录 |
| [`clinical-research-and-shift-templates`](https://github.com/871922384/clinical-research-and-shift-templates) | 科研与倒班可下载模板汇总 |
| [`871922384`](https://github.com/871922384/871922384) | GitHub Profile 总控页，汇总全部生态仓与线上站点 |

---

## English

### What this is

Twenty-six standard Agent Skill directories. Each one ships a `SKILL.md` with YAML frontmatter, explicit trigger conditions, an MCP-first workflow with a zero-auth JSON / REST fallback, a citation contract, and compliance boundaries.

Under the hood: **`jikeyan-research-mcp`** (31 read-only tools over stdio, v1.9.0) and **static public JSON catalogs plus a zero-auth REST API** (one `GET`, no signup). The statistics skills also ship zero-dependency Python CLIs as a fallback.

### Install

```bash
npx skills add 871922384/jikeyan-agent-skills
```

**Claude Code** (native plugin marketplace)

```text
/plugin marketplace add 871922384/jikeyan-agent-skills
/plugin install jikeyan-agent-skills@jikeyan-agent-skills
```

**Cursor / Codex / OpenClaw / Antigravity**

```bash
git clone https://github.com/871922384/jikeyan-agent-skills.git
cp -R jikeyan-agent-skills/skills/* <your agent skills directory>/
```

Directory names differ by version (`~/.cursor/skills`, `~/.codex/skills`, `~/.openclaw/skills`, or a workspace `.agent/skills`). Use whatever your agent documents, or symlink `skills/` in.

### The twenty-six skills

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

### Capability matrix

| | Biostat | Checklists | Writing | Journals | Shifts | Meta | Dx / DCA | Survival | Table 1 | Balance |
|---|---|---|---|---|---|---|---|---|---|---|
| Needs network | optional | optional | optional | optional | optional | optional | optional | optional | optional | optional |
| Needs API key | no | no | no | no | no | no | no | no | no | no |
| Deterministic dataset | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Produces files | code blocks | checklists | sentence drafts | shortlist tables | `.ics` | forest plot | ROC / DCA | KM curve | MD / LaTeX table | balance table |
| Handles user data | no | no | no | no | no | no | no | no | no | no |

### MCP configuration

```json
{
  "mcpServers": {
    "jikeyan-research-mcp": {
      "command": "npx",
      "args": ["-y", "jikeyan-research-mcp"]
    }
  }
}
```

No environment variables, tokens or cookies. Read-only, no telemetry.

### Without MCP

```bash
python3 scripts/query_public_catalog.py check
python3 scripts/query_public_catalog.py stat --outcome binary --groups 2 --design independent
python3 scripts/query_public_catalog.py journals --subject cardiology --no-apc
python3 scripts/query_public_catalog.py shift --template four_crews_three_shifts --start 2027-01-05 --days 14
```

Standard library only. Same static JSON, useful as a connectivity and schema probe.

### Discoverability keywords

`agent skills` · `clinical biostatistics` · `sample size` · `CONSORT` · `STROBE` · `PRISMA` · `STARD` · `TRIPOD` · `CARE` · `SCI writing` · `IMRaD` · `open access journals` · `no APC` · `shift roster` · `ics calendar` · `meta-analysis` · `forest plot` · `diagnostic accuracy` · `DeLong` · `decision curve` · `survival analysis` · `Kaplan-Meier` · `Cox regression` · `RMST` · `Table 1` · `baseline characteristics` · `propensity score` · `IPTW` · `covariate balance` · `SMD` · `Kish ESS` · `Table 2` · `logistic regression` · `modified Poisson` · `risk ratio` · `VIF` · `randomization` · `RCT` · `block randomization` · `stratified randomization` · `SHA-256` · `kappa` · `Gwet AC1` · `ICC` · `Bland-Altman` · `Lin CCC` · `Cronbach alpha` · `GRADE` · `summary of findings` · `certainty of evidence` · `NNT` · `absolute risk difference` · `multiple imputation` · `Rubin rules` · `Barnard-Rubin` · `FMI` · `tipping point` · `multiple testing` · `FDR` · `Bonferroni` · `Holm` · `Hochberg` · `Hommel` · `Sidak` · `Benjamini-Hochberg` · `group sequential` · `alpha spending` · `O'Brien-Fleming` · `Pocock` · `prediction model calibration` · `calibration slope` · `decision curve analysis` · `net benefit` · `NRI` · `IDI` · `Brier score` · `longitudinal data` · `linear mixed model` · `cluster randomised trial` · `design effect` · `dose-response` · `EC50` · `ED50` · `Hill curve` · `AFT` · `Weibull` · `parametric survival` · `interrupted time series` · `difference-in-differences` · `event study` · `nonparametric` · `Mann-Whitney` · `Hodges-Lehmann` · `Wilcoxon` · `Kruskal-Wallis` · `Fisher exact`
临床统计 · 样本量 · 报告规范 · 医学论文写作 · 开放获取期刊 · 倒班日历
臨床統計 · サンプルサイズ · 医学論文 · オープンアクセス · シフト表
bioestadística clínica · tamaño de muestra · revistas de acceso abierto · planificación de turnos
klinische Biostatistik · Stichprobengröße · Open-Access-Zeitschriften · Schichtplan
임상통계 · 표본크기 · 오픈액세스 저널 · 교대근무 달력
biostatistique clinique · taille d'échantillon · revues en libre accès · planning de gardes
bioestatística clínica · tamanho da amostra · periódicos de acesso aberto · escala de turnos

### Boundaries

- Research and personal scheduling support. **Not a medical device, not clinical decision software.**
- **No** commercial citation-metric values, **no** journal quartile or tier rankings, **no** institutional endorsement claims.
- **No** circumvention of paid access; only open-access records and CC-licensed links.
- **No** diagnosis, treatment or prescribing advice.
- **No** patient data or identifiable health information; templates use `[placeholders]`.
- **No** salary, overtime or allowance arithmetic; nominal hours describe a pattern only.
- Reporting items are machine-friendly paraphrases; the EQUATOR Network page remains authoritative.

### Development

```bash
python3 -m unittest discover -s tests -v      # frontmatter, manifests, URLs, compliance
python3 scripts/compliance_scan.py            # red-line scan, exit 0 required
```

The test suite is offline by default. Set `JK_LIVE=1` to additionally re-check every endpoint over the network.

### Licence

MIT for code and documentation. Datasets are CC-BY-4.0 — keep the attribution line when redistributing. See [LICENSE](LICENSE).
