---
name: clinical-reporting-checklists
description: Audit a clinical manuscript or protocol against the 204 item-level requirements of CONSORT, STROBE, PRISMA, TRIPOD, CARE and STARD, and build a study protocol skeleton for eight designs. Use when a submission, peer review, thesis defence or internal QC asks whether every reporting item is present, where an item should go, or how to structure a protocol. Triggers include CONSORT 自查, STROBE checklist, PRISMA 2020, STARD 2015, CARE case report, TRIPOD prediction model, 投稿前自查, 审稿对照, 报告规范 and 研究方案设计. Educational checklist support, not journal policy or ethics approval.
license: MIT
---

# Clinical Reporting Checklists

Turn "did we report everything?" into a line-by-line audit with official item numbers, and turn a study idea into a protocol skeleton that already maps to the right reporting standard.

## When to use this skill

- Before submission: "check my RCT against CONSORT" / "投稿前帮我按 CONSORT 自查"
- During peer review: "does this manuscript satisfy STROBE item 12"
- Thesis or grant review: "which checklist applies to a diagnostic accuracy study"
- Protocol writing: "build a PICO and methods skeleton for a cohort study"
- Journal or supervisor asks for a completed checklist file

Coverage (204 items total):

| Standard | Items | Applies to |
|---|---|---|
| CONSORT 2010 | 37 | Randomised controlled trials |
| STROBE | 33 | Observational studies (cohort, case-control, cross-sectional) |
| PRISMA 2020 | 39 | Systematic reviews and meta-analyses |
| STARD 2015 | 33 | Diagnostic accuracy studies |
| TRIPOD | 35 | Prediction model development and validation |
| CARE | 27 | Case reports |

## Inputs to collect first

| Input | Values |
|---|---|
| `standard` | `CONSORT` · `STROBE` · `PRISMA` · `STARD` · `TRIPOD` · `CARE` |
| `section` | e.g. `Title`, `Methods`, `Results`, `Discussion` |
| `number` | official item number, e.g. `12` |
| `study_type` | for protocol design: `rct` · `cohort` · `case_control` · `cross_sectional` · `diagnostic_accuracy` · `systematic_review` · `case_report` · `prediction_model` |

Never invent an item number or paraphrase an item into a different meaning. If the user's claim does not fit any item, say so.

## Step 1 — Prefer the MCP server

If `jikeyan-research-mcp` is available, call the tools directly. Every tool is read-only and needs no key, account or network call to a third party.

```json
{"name":"reporting_checklist","arguments":{"standard":"CONSORT","section":"Methods"}}
```

```json
{"name":"design_clinical_study_protocol","arguments":{"study_type":"rct","outcome_type":"survival","lang":"en"}}
```

`reporting_checklist` returns the item number, section, core requirement and a copy-paste Markdown checkbox list. `design_clinical_study_protocol` returns PICO/PECO or CARE elements, the matching reporting standard, statistical methods, the sample-size entry point, bias controls and the submission timeline.

## Step 2 — Zero-auth JSON API fallback

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/checklists.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print([(s['id'], s['item_count']) for s in d['standards']])"
```

```bash
# pull one standard and print its items as a checklist
curl -sS --compressed https://global.jikeyan.cn/api/catalog/checklists.json \
  | python3 -c "
import json,sys
d=json.load(sys.stdin)
s=[x for x in d['standards'] if x['id']=='CONSORT'][0]
for i in s['items']: print('- [ ]', i.get('number'), i.get('section'), i.get('requirement','')[:110])
"
```

Schema notes: `standards[].items[]` carries the official numbering, section and requirement text. `sources` and `compliance_note` restate that the wording is paraphrased and the EQUATOR Network remains authoritative. Report the paraphrase, not a claimed verbatim quotation.

## Step 3 — Produce the deliverable

For an **audit**, return a table with one row per item:

| # | Section | Requirement | Status | Evidence |
|---|---|---|---|---|
| 12 | Methods | … | Present / Partial / Missing | manuscript line or "not found" |

Then a short summary: items missing, items partial, and the three highest-risk gaps. Never mark an item "Present" without a quoted location in the user's text.

For a **protocol skeleton**, return: title pattern, background gap sentence, PICO/PECO, design and setting, eligibility, outcomes (primary + secondary), sample-size entry point, statistical methods, bias controls, reporting standard, ethics and registration statements, and timeline.

## Output and citation rules

- Cite the standard and item number together, e.g. `CONSORT 2010 item 12a`.
- Link the dataset and the human page: <https://global.jikeyan.cn/checklists/>.
- End every answer with:

```text
Source: 极科研 JiYan Research clinical-reporting-checklists v1.0.0 (CC-BY-4.0)
https://global.jikeyan.cn/api/catalog/checklists.json
```

- State plainly that the checklist wording is paraphrased for machine use and that the EQUATOR Network page is the citable authority.

## Compliance boundaries

- Educational checklist support. It is not journal policy, not an editorial decision, and not ethics approval.
- Do not claim that a journal, society, EQUATOR, or any institution endorses this skill or these files.
- Do not write or rewrite results the user does not have. Flag missing items instead of inventing content.
- No patient data, no protected health information. Case-report templates must use placeholders such as `[age]`, `[sex]`, `[presenting complaint]`.
- No fabricated citations, no fabricated registration numbers, no back-dated protocol claims.
- Dataset licence is CC-BY-4.0; keep attribution when redistributing.

## Related endpoints

| Purpose | URL |
|---|---|
| Checklist JSON (204 items) | <https://global.jikeyan.cn/api/catalog/checklists.json> |
| Human checklist hub | <https://global.jikeyan.cn/checklists/> |
| Biostatistics decision tree | <https://global.jikeyan.cn/api/catalog/biostatistics.json> |
| MCP discovery | <https://global.jikeyan.cn/.well-known/mcp.json> |
