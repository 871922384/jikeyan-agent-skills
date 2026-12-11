---
name: open-medical-journal-finder
description: Find a legitimate open-access home for a biomedical manuscript among 7,500 DOAJ and OpenAlex journals, filter the 1,582 records explicitly flagged as no-APC, and route by any of 41 disciplines. Use when choosing a target journal, checking whether a journal is genuinely open access, confirming an ISSN or DOI, or building a shortlist that fits a budget and a scope. Triggers include 选刊, 投稿期刊推荐, open access journal, DOAJ, no APC journal, 免版面费期刊, ISSN lookup, DOI lookup, PubMed ID, 心血管期刊 and 护理期刊. Bibliographic facts only, no prestige rankings.
license: MIT
---

# Open Medical Journal Finder

Build a defensible shortlist from factual metadata, not from journal prestige folklore.

## When to use this skill

- "Which open-access journals publish sepsis biomarker work" / "脓毒症标志物投哪些 OA 期刊"
- "I have no budget — which of these have no article processing charge"
- "Is this journal really in DOAJ" / "这个 ISSN 是哪个刊"
- "Look up this DOI and give me a Vancouver citation"
- "My paper is nursing — list nursing OA journals"

Do **not** use it to rank journals by prestige, to predict acceptance, or to find a venue that skips peer review.

## What the dataset actually contains

| Field | Meaning |
|---|---|
| 7,500 journals | Medical, nursing, clinical, public-health, pharmaceutical and biomedical OA titles |
| 41 subject slugs | from `medicine` (2,529) and `genetics` (1,216) down to `occupational-health` (24) |
| 1,582 records | `has_apc` explicitly `false` — no APC declared |
| 3,505 records | `has_apc` `true`, with `apc_amount` and `apc_currency` when disclosed |
| remaining records | APC status not disclosed — treat as unknown, never as free |

The **search index** (`oa-journals-search.json`, 7,500 records, 6 fields each) is compact and fast. The **full catalog** (`oa-journals.json`) adds publisher, country, languages, licence, homepage, DOAJ link, OpenAlex id and `works_count`.

Verified subject slugs include `medicine`, `genetics`, `public-health`, `microbiology`, `surgery`, `pharmacology`, `nursing`, `oncology`, `pediatrics`, `neurology`, `infectious-diseases`, `dentistry`, `psychiatry`, `cardiology`, `radiology`, `critical-care`, `anesthesiology`, `pathology`, `urology`, `nutrition`, `ophthalmology`, `dermatology`, `geriatrics`, `biostatistics`, `hematology`, `emergency-medicine`, `immunology`, `occupational-health` and 13 more.

## Step 1 — Prefer the MCP server

If `jikeyan-research-mcp` is available, call the tools directly. Every tool is read-only and needs no key, account or network call to a third party.

```json
{"name":"search_oa_medical_journals","arguments":{"query":"cardiology","subject":"cardiology","no_apc_only":false,"limit":10}}
```

```json
{"name":"lookup_doi_pmid","arguments":{"identifier":"10.1136/bmj.n71"}}
```

```json
{"name":"search_open_access","arguments":{"query":"sepsis biomarkers","source":"all","max_results":5,"license":"CC-BY"}}
```

- `search_oa_medical_journals` — offline, sub-second, ranked by `works_count`, limit 1–50.
- `lookup_doi_pmid` — bibliographic lookup through Crossref, NCBI PubMed E-utilities and Europe PMC; returns Vancouver, APA 7 and GB-T 7714 citations.
- `search_open_access` — legal OA literature search through Europe PMC, OpenAlex and DOAJ, with source and licence tagging on every hit.

## Step 2 — Zero-auth JSON API fallback

```bash
# shortlist no-APC cardiology journals
curl -sS --compressed https://global.jikeyan.cn/api/catalog/oa-journals-search.json \
  | python3 -c "
import json,sys
d=json.load(sys.stdin)
rows=[j for j in d['journals'] if 'cardiology' in j['subjects'] and j['has_apc'] is False]
rows.sort(key=lambda j:-(j['works_count'] or 0))
for j in rows[:10]: print(j['title'], '|', j['eissn'], '|', j['works_count'])
print(len(rows), 'no-APC cardiology journals')
"
```

Filter rules that matter:

- `has_apc is False` means **explicitly no APC**. `has_apc is True` means an APC exists. A missing `has_apc` key means **undisclosed** — never describe those as free to publish.
- `has_apc is True` with a numeric `apc_amount` is the only case where you may state a fee, and you must quote the currency and the harvest date.
- Discipline routing has a real page per slug, e.g. <https://global.jikeyan.cn/journals/subject/cardiology/> and the English mirror <https://global.jikeyan.cn/en/journals/subject/cardiology/>.
- Journal-level pages follow `/journals/<slug>/`; the index is <https://global.jikeyan.cn/journals/>.

## Step 3 — Produce the deliverable

Return a table, sorted by the user's stated priority (scope fit, APC, speed, reach):

| Journal | ISSN / eISSN | Subjects | APC | Licence | Indexed in | Links |
|---|---|---|---|---|---|---|

Then:

1. **Scope rationale** — one sentence per journal tying its scope to the manuscript's topic, taken from `subjects`.
2. **Cost reality** — state APC as `none declared`, `USD 2,090`, or `not disclosed`. Never infer.
3. **Verification step** — tell the user to confirm the current APC and scope on the journal's own homepage before submitting, because APC policy changes.
4. **Next action** — 3 to 5 targets, ordered, with the one concrete reason each made the list.

## Output and citation rules

- Quote metadata exactly: title, ISSN/eISSN, `has_apc`, `apc_amount` + `apc_currency`, `works_count`, and the harvest date from the dataset header.
- Link the journal page and the subject page you used.
- End every answer with:

```text
Source: 极科研 JiYan Research open-medical-journals v2.0.0, harvested 2026-12-11 from DOAJ + OpenAlex (CC-BY-4.0)
https://global.jikeyan.cn/api/catalog/oa-journals-search.json
```

- Note that inclusion in this dataset is not an endorsement by DOAJ, OpenAlex, any publisher, or any indexing service.

## Compliance boundaries

- **No prestige metrics.** Do not state, estimate or rank by any commercial citation metric, any quartile, any tier system, or any national division scheme. The dataset deliberately stores none, and this skill must not invent them.
- **No acceptance predictions**, no "high chance of acceptance", no peer-review-skipping venues.
- **Paid access is never circumvented.** Only open-access records and CC-licensed links are surfaced; leaked copies, shared credentials and subscription workarounds are out of scope.
- **No patient data**, no protected health information, no manuscript content beyond what the user supplies.
- **No medical advice** and no clinical claims about a journal's quality of care.
- Do not claim endorsement by any journal, publisher, funder, university or hospital.
- Dataset licence is CC-BY-4.0; keep attribution when redistributing.

## Related endpoints

| Purpose | URL |
|---|---|
| Search index JSON (7,500) | <https://global.jikeyan.cn/api/catalog/oa-journals-search.json> |
| Full catalog JSON | <https://global.jikeyan.cn/api/catalog/oa-journals.json> |
| Journal index | <https://global.jikeyan.cn/journals/> |
| Subject route example | <https://global.jikeyan.cn/journals/subject/cardiology/> |
| MCP discovery | <https://global.jikeyan.cn/.well-known/mcp.json> |
