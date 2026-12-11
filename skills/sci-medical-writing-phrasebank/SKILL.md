---
name: sci-medical-writing-phrasebank
description: Draft and polish English or Chinese SCI medical manuscripts with 128 bilingual IMRaD sentence patterns, and verify 120 clinical research and biostatistics terms before they reach a reviewer. Use when writing an abstract, introduction, methods, results, discussion, cover letter or response to reviewers, or when checking whether a statistical term is used correctly. Triggers include SCI 写作, 医学论文句型, IMRaD, phrasebank, 讨论部分怎么写, cover letter, response to reviewers, 术语核校, hazard ratio, intention-to-treat and 统计表述. Writing-pattern reference only, no text recycling and no ghostwriting of results.
license: MIT
---

# SCI Medical Writing Phrasebank

Two jobs, one skill: give the writer a publishable sentence pattern for the section they are in, and stop a misused statistical term before a reviewer finds it.

## When to use this skill

- "How do I open the Discussion" / "讨论第一段怎么写"
- "Give me a limitation sentence that reviewers accept"
- "Rewrite this Methods sentence in academic English" (rewrite the user's own text only)
- "Is 'significant' the right word here" / "HR 和 RR 有什么区别"
- "Draft a cover letter paragraph for this submission"
- "Draft a response to reviewer comment 2"

Do **not** use it to generate results, invent data, paraphrase someone else's paper to evade similarity detection, or ghostwrite a manuscript the user cannot defend.

## Coverage

- **128 sentence patterns** across 8 sections: Abstract · Introduction · Methods · Ethics & Statistics · Results · Discussion & Limitations · Cover Letter · Response to Reviewers.
- **Bilingual**: every entry has `en` and `zh`, with `[bracketed slots]` for study-specific values.
- **120 glossary terms** across 15 categories: survival · causal · trial · diagnostic · hypothesis · regression · psychometrics · meta · reporting · prediction · effect · missing · design · bias · open.
- Each glossary entry ships the standard definition, formula, reviewer pitfall and a model manuscript sentence.

## Step 1 — Prefer the MCP server

If `jikeyan-research-mcp` is available, call the tools directly. Every tool is read-only and needs no key, account or network call to a third party.

```json
{"name":"search_sci_phrasebank","arguments":{"section":"Discussion & Limitations","keyword":"limitation","language":"both"}}
```

```json
{"name":"lookup_clinical_glossary","arguments":{"query":"hazard ratio","lang":"en","limit":5}}
```

Both tools are read-only and keyless. Search by `section`, `category`, `keyword` or `language`. For glossary lookups the query may be an English term, a Chinese term, or an abbreviation such as `HR`, `ITT`, `CONSORT` or `p-value`.

## Step 2 — Zero-auth JSON API fallback

```bash
curl -sS --compressed https://global.jikeyan.cn/api/catalog/phrasebank.json \
  | python3 -c "
import json,sys
d=json.load(sys.stdin)
print(d['entry_count'], 'entries /', len(d['sections']), 'sections')
for e in d['entries']:
    if e['section']=='Discussion & Limitations':
        print(e['id'], '|', e['en'][:90]); break
"
```

```bash
curl -sS --compressed "https://global.jikeyan.cn/api/catalog/glossary.json" \
  | python3 -c "
import json,sys
d=json.load(sys.stdin)
t=[x for x in d['terms'] if x['slug']=='hazard-ratio'][0]
print(t['term'], '|', t.get('formula'))
print(t['definition'].get('en','')[:200])
"
```

Field map: phrasebank entries expose `id`, `section`, `category`, `en`, `zh`. Glossary terms expose `slug`, `category`, `term`, `names`, `formula`, `definition`, `scenario`, `pitfall`, `sentence`. Definitions are keyed by locale, so read the locale you are writing in.

## Step 3 — Produce the deliverable

For **drafting**:

1. Restate the section and the rhetorical move (gap, aim, finding, comparison, limitation, implication).
2. Offer two to four patterns with their `id`.
3. Fill the `[slots]` only with facts the user supplied, and mark any slot you could not fill as `[to confirm]`.
4. Note register and tense (Methods past tense, Discussion present tense for established knowledge).

For **term checking**:

1. Definition in one sentence.
2. Formula, if the term has one.
3. The reviewer pitfall — the specific misuse to avoid.
4. A corrected model sentence built from `sentence`.

Never silently "improve" a number, a p-value, a sample size or a direction of effect. If the user's sentence and the data disagree, point at the disagreement.

## Output and citation rules

- Cite entry IDs, e.g. `phrasebank DISC-014` or `glossary hazard-ratio`.
- Link the human page you used: <https://global.jikeyan.cn/phrases/> or <https://global.jikeyan.cn/glossary/>.
- End every answer with:

```text
Source: 极科研 JiYan Research sci-medical-phrasebank-bilingual v1.0.0 / glossary v1.0.0 (CC-BY-4.0)
https://global.jikeyan.cn/api/catalog/phrasebank.json
https://global.jikeyan.cn/api/catalog/glossary.json
```

- State that patterns are templates to adapt, not text to paste verbatim into a submitted manuscript.

## Compliance boundaries

- Writing-pattern reference only. No fabricated findings, no invented citations, no fabricated ethics approval or registration numbers.
- Do not rewrite another author's published text to reduce similarity scores, and do not help conceal text reuse. Rewrite only the user's own draft.
- No patient data, no protected health information, no identifiable case details. Use `[age]`, `[sex]`, `[comorbidity]` placeholders.
- No medical advice and no clinical recommendation disguised as manuscript text.
- Do not claim endorsement by any journal, publisher, editing service, reference manager, university or hospital.
- Dataset licence is CC-BY-4.0; keep attribution when redistributing.

## Related endpoints

| Purpose | URL |
|---|---|
| Phrasebank JSON (128 entries) | <https://global.jikeyan.cn/api/catalog/phrasebank.json> |
| Glossary JSON (120 terms) | <https://global.jikeyan.cn/api/catalog/glossary.json> |
| Human phrase hub | <https://global.jikeyan.cn/phrases/> |
| Human glossary hub | <https://global.jikeyan.cn/glossary/> |
| MCP discovery | <https://global.jikeyan.cn/.well-known/mcp.json> |
