#!/usr/bin/env python3
"""Query the 极科研 (JiYan Research) public catalogs with the Python standard library only.

No third-party packages, no API key, no authentication. Every catalog is a static
JSON file served over HTTPS, so this script doubles as a connectivity test and as a
field-structure probe before you write your own client.

Examples
--------
    python3 scripts/query_public_catalog.py list
    python3 scripts/query_public_catalog.py check
    python3 scripts/query_public_catalog.py structure --catalog phrasebank
    python3 scripts/query_public_catalog.py search --catalog phrasebank --query limitation
    python3 scripts/query_public_catalog.py stat --outcome binary --groups 2 --design independent
    python3 scripts/query_public_catalog.py checklist --standard CONSORT --section Methods
    python3 scripts/query_public_catalog.py glossary --query "hazard ratio"
    python3 scripts/query_public_catalog.py journals --subject cardiology --no-apc
    python3 scripts/query_public_catalog.py shift --template four_crews_three_shifts --start 2027-01-05 --days 14

Offline use: pass --from-file PATH to any read subcommand to parse a JSON file you
already downloaded.

Licence: MIT for this script. The datasets are CC-BY-4.0; keep the attribution.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import sys
import urllib.error
import urllib.request

UA = "jikeyan-agent-skills/1.0 (+https://github.com/871922384/jikeyan-agent-skills)"

CATALOGS = {
    "biostatistics": "https://global.jikeyan.cn/api/catalog/biostatistics.json",
    "checklists": "https://global.jikeyan.cn/api/catalog/checklists.json",
    "phrasebank": "https://global.jikeyan.cn/api/catalog/phrasebank.json",
    "glossary": "https://global.jikeyan.cn/api/catalog/glossary.json",
    "oa-journals": "https://global.jikeyan.cn/api/catalog/oa-journals.json",
    "oa-journals-search": "https://global.jikeyan.cn/api/catalog/oa-journals-search.json",
    "shift-templates": "https://jipaiban.junshian.cn/catalog/shift-templates.json",
    "agent-card": "https://global.jikeyan.cn/.well-known/agent.json",
    "mcp-manifest": "https://global.jikeyan.cn/.well-known/mcp.json",
    "openapi": "https://global.jikeyan.cn/.well-known/openapi.json",
    "shift-agent-card": "https://jipaiban.junshian.cn/.well-known/agent.json",
}

TEXT_DOCS = {
    "llms": "https://global.jikeyan.cn/llms.txt",
    "llms-full": "https://global.jikeyan.cn/llms-full.txt",
    "shift-llms-full": "https://jipaiban.junshian.cn/llms-full.txt",
}


# --------------------------------------------------------------------------- io


def fetch(url: str, timeout: float = 30.0) -> bytes:
    """GET a URL and return the body. Raises RuntimeError with the HTTP status."""
    req = urllib.request.Request(
        url, headers={"User-Agent": UA, "Accept-Encoding": "identity"}
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except urllib.error.HTTPError as exc:  # pragma: no cover - network path
        raise RuntimeError(f"HTTP {exc.code} for {url}") from exc
    except urllib.error.URLError as exc:  # pragma: no cover - network path
        raise RuntimeError(f"network error for {url}: {exc.reason}") from exc


def load_json(catalog: str, from_file: str | None = None) -> dict:
    if from_file:
        with open(from_file, "r", encoding="utf-8") as fh:
            return json.load(fh)
    if catalog not in CATALOGS:
        raise SystemExit(f"unknown catalog {catalog!r}; run `list` to see the options")
    return json.loads(fetch(CATALOGS[catalog]).decode("utf-8"))


def emit(payload) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2))


# --------------------------------------------------------------------- commands


def cmd_list(_args) -> int:
    rows = [{"catalog": k, "url": v} for k, v in CATALOGS.items()]
    rows += [{"catalog": k + " (text)", "url": v} for k, v in TEXT_DOCS.items()]
    emit(rows)
    return 0


def cmd_check(args) -> int:
    import urllib.request as _u

    targets = list(CATALOGS.items()) + list(TEXT_DOCS.items())
    failures = 0
    for name, url in targets:
        req = _u.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
        try:
            with _u.urlopen(req, timeout=args.timeout) as resp:
                status = resp.status
                nbytes = len(resp.read())
            print(f"{status}  {nbytes:>9}  {name:<18} {url}")
            if status != 200:
                failures += 1
        except urllib.error.HTTPError as exc:
            print(f"{exc.code}  {'-':>9}  {name:<18} {url}")
            failures += 1
        except urllib.error.URLError as exc:
            print(f"ERR  {'-':>9}  {name:<18} {url}  ({exc.reason})")
            failures += 1
    print(f"\n{len(targets) - failures}/{len(targets)} endpoints returned HTTP 200")
    return 1 if failures else 0


def cmd_structure(args) -> int:
    data = load_json(args.catalog, args.from_file)
    out = {"catalog": args.catalog, "top_level_keys": list(data)}
    for key, value in data.items():
        if isinstance(value, list):
            out[key] = {
                "type": "list",
                "length": len(value),
                "item_keys": sorted(value[0]) if value and isinstance(value[0], dict) else None,
            }
        else:
            out[key] = {"type": type(value).__name__, "value": value}
    emit(out)
    return 0


def _flatten(value) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return " ".join(_flatten(v) for v in value)
    if isinstance(value, dict):
        return " ".join(_flatten(v) for v in value.values())
    return "" if value is None else str(value)


def cmd_search(args) -> int:
    data = load_json(args.catalog, args.from_file)
    rows = data.get("entries") or data.get("terms") or data.get("journals") or []
    needle = (args.query or "").lower()
    hits = [r for r in rows if needle in _flatten(r).lower()]
    if args.section:
        hits = [r for r in hits if str(r.get("section", "")).lower() == args.section.lower()]
    print(f"{len(hits)} match(es) in {args.catalog}\n")
    for row in hits[: args.limit]:
        label = row.get("id") or row.get("slug") or row.get("title")
        print(f"[{label}] {row.get('section') or row.get('category') or ''}")
        print(f"  EN: {row.get('en') or row.get('term') or row.get('title') or ''}")
        if row.get("zh"):
            print(f"  ZH: {row['zh']}")
        if row.get("definition"):
            d = row["definition"]
            text = d.get("en") if isinstance(d, dict) else d
            print(f"  DEF: {str(text)[:220]}")
        print()
    return 0


def cmd_stat(args) -> int:
    data = load_json("biostatistics", args.from_file)
    provided = {
        "outcome_type": args.outcome,
        "groups": args.groups,
        "design": args.design,
        "distribution": args.distribution,
        "covariates": args.covariates,
    }
    provided = {k: v for k, v in provided.items() if v is not None}
    for rule in data["rules"]:
        when = rule["when"]
        if all(provided.get(k) == v for k, v in when.items()):
            emit(
                {
                    "rule_id": rule["id"],
                    "matched_on": when,
                    "primary_test": rule["primary_test"],
                    "nonparametric_alternative": rule.get("nonparametric_alternative"),
                    "effect_size": rule.get("effect_size"),
                    "assumptions": rule.get("assumptions"),
                    "r_code": rule.get("r_code"),
                    "python_code": rule.get("python_code"),
                    "notes": rule.get("notes"),
                    "dataset": data.get("name"),
                    "version": data.get("version"),
                }
            )
            return 0
    print("no rule matched; check the accepted values:", file=sys.stderr)
    emit(data["inputs"])
    return 2


def cmd_checklist(args) -> int:
    data = load_json("checklists", args.from_file)
    std = [s for s in data["standards"] if s["id"].upper() == args.standard.upper()]
    if not std:
        ids = [s["id"] for s in data["standards"]]
        raise SystemExit(f"unknown standard {args.standard!r}; choose from {ids}")
    items = std[0]["items"]
    if args.section:
        items = [i for i in items if str(i.get("section", "")).lower() == args.section.lower()]
    print(f"{std[0]['id']} — {std[0]['name']} ({len(items)} item(s) shown)\n")
    for item in items:
        print(f"- [ ] {item.get('number')}. {item.get('section')}: {item.get('requirement', '')}")
    return 0


def cmd_glossary(args) -> int:
    data = load_json("glossary", args.from_file)
    needle = args.query.lower()
    hits = [t for t in data["terms"] if needle in _flatten(t).lower()]
    print(f"{len(hits)} of {data['term_count']} terms match {args.query!r}\n")
    for term in hits[: args.limit]:
        print(f"{term['term']}  [{term['slug']}]  category={term['category']}")
        if term.get("formula"):
            print(f"  formula: {term['formula']}")
        definition = term.get("definition", {})
        text = definition.get(args.lang) if isinstance(definition, dict) else definition
        if text:
            print(f"  {str(text)[:300]}")
        pitfall = term.get("pitfall", {})
        if isinstance(pitfall, dict) and pitfall.get(args.lang):
            print(f"  pitfall: {pitfall[args.lang][:220]}")
        print()
    return 0


def cmd_journals(args) -> int:
    data = load_json("oa-journals-search", args.from_file)
    rows = data["journals"]
    if args.subject:
        rows = [j for j in rows if args.subject in (j.get("subjects") or [])]
    if args.query:
        q = args.query.lower()
        rows = [
            j
            for j in rows
            if q in str(j.get("title", "")).lower()
            or q in str(j.get("eissn") or "").lower()
            or q in str(j.get("issn") or "").lower()
        ]
    if args.no_apc:
        rows = [j for j in rows if j.get("has_apc") is False]
    rows.sort(key=lambda j: -(j.get("works_count") or 0))
    print(f"{len(rows)} journal(s) matched (showing {min(args.limit, len(rows))})\n")
    for j in rows[: args.limit]:
        apc = "no APC declared" if j.get("has_apc") is False else (
            "APC" if j.get("has_apc") is True else "APC undisclosed"
        )
        print(f"{j['title']}")
        print(f"  eISSN {j.get('eissn') or '-'} | {apc} | works {j.get('works_count') or 0} | {', '.join(j.get('subjects') or [])}")
        print(f"  https://global.jikeyan.cn/journals/{j['slug']}/")
        print()
    return 0


def cmd_shift(args) -> int:
    data = load_json("shift-templates", args.from_file)
    tpl = None
    for candidate in data["templates"]:
        if args.template in (candidate["id"], candidate.get("name_en"), candidate.get("name_zh")):
            tpl = candidate
            break
    if not tpl:
        ids = [t["id"] for t in data["templates"]]
        raise SystemExit(f"unknown template {args.template!r}; choose from {ids}")
    start = _dt.date.fromisoformat(args.start)
    cycle = tpl["cycle"]
    types = {t["code"]: t for t in tpl["shift_types"]}
    print(f"{tpl['name_en']} / {tpl['name_zh']}  (cycle {tpl['cycle_length_days']} d)\n")
    print(f"{'date':<12}{'weekday':<10}{'code':<8}{'start':<8}{'end':<8}hours")
    for offset in range(args.days):
        day = start + _dt.timedelta(days=offset)
        code = cycle[offset % len(cycle)]
        info = types.get(code, {})
        print(
            f"{day.isoformat():<12}{day.strftime('%a'):<10}{code:<8}"
            f"{str(info.get('start', '-')):<8}{str(info.get('end', '-')):<8}{info.get('hours', '-')}"
        )
    print("\nNominal hours describe the pattern only. No remuneration calculation is performed.")
    return 0


# ------------------------------------------------------------------------ main


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Query the public 极科研 / 极排班 JSON catalogs with zero dependencies."
    )
    parser.add_argument("--timeout", type=float, default=30.0, help="per-request timeout in seconds")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="list every catalog and discovery endpoint")

    check = sub.add_parser("check", help="fetch every endpoint and print its HTTP status")
    check.set_defaults(func=cmd_check)

    structure = sub.add_parser("structure", help="print top-level keys and list lengths")
    structure.add_argument("--catalog", required=True, choices=sorted(CATALOGS))
    structure.add_argument("--from-file")
    structure.set_defaults(func=cmd_structure)

    search = sub.add_parser("search", help="free-text search inside phrasebank or glossary")
    search.add_argument("--catalog", required=True, choices=["phrasebank", "glossary"])
    search.add_argument("--query", default="")
    search.add_argument("--section")
    search.add_argument("--limit", type=int, default=5)
    search.add_argument("--from-file")
    search.set_defaults(func=cmd_search)

    stat = sub.add_parser("stat", help="match the 49-rule biostatistics decision tree")
    stat.add_argument("--outcome", choices=["continuous", "binary", "survival", "ordinal", "count"])
    stat.add_argument("--groups", type=int, choices=[1, 2, 3])
    stat.add_argument("--design", choices=["independent", "paired"])
    stat.add_argument("--distribution", choices=["normal", "non_normal", "unknown"])
    stat.add_argument("--covariates", type=lambda v: v.lower() == "true", choices=[True, False])
    stat.add_argument("--from-file")
    stat.set_defaults(func=cmd_stat)

    checklist = sub.add_parser("checklist", help="print a reporting checklist as markdown boxes")
    checklist.add_argument("--standard", required=True)
    checklist.add_argument("--section")
    checklist.add_argument("--from-file")
    checklist.set_defaults(func=cmd_checklist)

    glossary = sub.add_parser("glossary", help="look up a clinical research term")
    glossary.add_argument("--query", required=True)
    glossary.add_argument("--lang", default="en", choices=["en", "zh"])
    glossary.add_argument("--limit", type=int, default=3)
    glossary.add_argument("--from-file")
    glossary.set_defaults(func=cmd_glossary)

    journals = sub.add_parser("journals", help="search 7,500 open-access medical journals")
    journals.add_argument("--subject", help="one of the 41 discipline slugs, e.g. cardiology")
    journals.add_argument("--query", help="title, ISSN or eISSN fragment")
    journals.add_argument("--no-apc", action="store_true", help="only records with has_apc=false")
    journals.add_argument("--limit", type=int, default=10)
    journals.add_argument("--from-file")
    journals.set_defaults(func=cmd_journals)

    shift = sub.add_parser("shift", help="expand a shift-cycle template over a date range")
    shift.add_argument("--template", required=True)
    shift.add_argument("--start", required=True, help="YYYY-MM-DD")
    shift.add_argument("--days", type=int, default=14)
    shift.add_argument("--from-file")
    shift.set_defaults(func=cmd_shift)

    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "list":
        return cmd_list(args)
    if args.command == "check":
        args.timeout = args.timeout
        return cmd_check(args)
    try:
        return args.func(args)
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
