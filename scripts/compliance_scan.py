#!/usr/bin/env python3
"""Offline compliance red-line scanner for this repository.

The scanner is deliberately dependency-free and network-free so it can run in CI on
every push. It looks for *assertive* uses of claims this project refuses to publish:
journal prestige metrics, ranking tiers, endorsement claims, paid-access workarounds,
medical advice, patient identifiers, and remuneration arithmetic.

A match is ignored when it sits inside a negated clause ("no ...", "never ...",
"not ...", "不..."), because the documentation has to be able to say what it does
not do. Negation detection stops at the previous sentence boundary.

Usage
-----
    python3 scripts/compliance_scan.py            # scan the repo
    python3 scripts/compliance_scan.py PATH ...   # scan specific files or dirs
    python3 scripts/compliance_scan.py --quiet    # exit code only

Exit code 0 means zero violations.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# The scanner's own patterns and the unit tests necessarily contain the banned
# tokens as literals, so they are not scanned.
EXCLUDE_PARTS = {"__pycache__", ".git"}
EXCLUDE_FILES = {
    "scripts/compliance_scan.py",
    "tests/test_skills.py",
}

TEXT_SUFFIXES = {".md", ".json", ".py", ".yml", ".yaml", ".txt", ".ics"}

RULES = [
    {
        "id": "metric-value",
        "why": "commercial citation-metric value",
        "pattern": r"(?i)\bimpact\s+factor\b[^.\n]{0,20}?\d+(?:\.\d+)?",
        "allow_negated": False,
    },
    {
        "id": "metric-value-zh",
        "why": "commercial citation-metric value in Chinese",
        "pattern": r"影响因子[^。\n]{0,20}?\d",
        "allow_negated": False,
    },
    {
        "id": "rank-tier",
        "why": "journal quartile or national ranking tier",
        "pattern": (
            r"(?i)\bJCR\b|\bjournal\s+citation\s+reports?\b|\bSCI\s*[一二三四]区"
            r"|中科院\s*(?:分区|[一二三四]区)|\bCAS\s*Q[1-4]"
        ),
        "allow_negated": True,
    },
    {
        "id": "quartile-word",
        "why": "quartile-based prestige claim",
        "pattern": r"(?i)\b(?:Q[1-4]\s*(?:journal|分区)|top[- ]quartile|first[- ]quartile)\b",
        "allow_negated": True,
    },
    {
        "id": "tool-endorsement",
        "why": "reference-manager endorsement claim",
        "pattern": (
            r"(?i)(?:zotero|endnote|mendeley)[^.\n]{0,25}"
            r"(?:official|官方|endors|认证|背书|推荐)"
            r"|(?:官方|official)[^.\n]{0,25}(?:zotero|endnote|mendeley)"
        ),
        "allow_negated": True,
    },
    {
        "id": "institution-endorsement",
        "why": "hospital or government endorsement claim",
        "pattern": (
            r"(?i)(?:hospital|医院|卫健委|health\s+system)[^.\n]{0,20}"
            r"(?:official(?:ly)?\s+(?:endorsed|approved|recommended)"
            r"|官方\s*(?:推荐|背书|认证|指定)|指定单位)"
        ),
        "allow_negated": True,
    },
    {
        "id": "paid-access-workaround",
        "why": "paid-access circumvention",
        "pattern": r"(?i)(?:bypass|circumvent|破解|绕过)[^.\n]{0,40}(?:paywall|付费墙|subscription|订阅)",
        "allow_negated": True,
    },
    {
        "id": "shadow-library",
        "why": "shadow-library reference",
        "pattern": r"(?i)sci-?hub|\blibgen\b|z-librar",
        "allow_negated": True,
    },
    {
        "id": "medical-advice",
        "why": "medical advice or treatment recommendation",
        "pattern": (
            r"(?i)(?:provide|offer|give|generate)[^.\n]{0,25}"
            r"(?:medical|clinical)\s+(?:advice|diagnosis|treatment\s+recommendation)"
            r"|(?:给出|提供|生成)[^。\n]{0,20}(?:诊断建议|用药建议|处方建议|治疗方案建议)"
        ),
        "allow_negated": True,
    },
    {
        "id": "patient-identifier",
        "why": "patient identifier or protected health information",
        "pattern": (
            r"(?i)\bMRN\b\s*[:：]|(?:患者姓名|身份证号|住院号|手机号)\s*[:：]"
            r"|(?<!\d)\d{17}[\dXx](?!\d)"
        ),
        "allow_negated": False,
    },
    {
        "id": "remuneration",
        "why": "wage, overtime or payroll arithmetic",
        "pattern": (
            r"(?i)(?:salary|wage|payroll|overtime|加班费|工资|薪资|时薪|夜班费|津贴)"
            r"[^.\n]{0,25}[¥$€￥]\s*\d"
            r"|(?:salary|wage|payroll|加班费|工资|薪资|时薪)[^.\n]{0,15}"
            r"(?:per\s+hour|每小时|/h\b|/小时)"
            r"|时薪\s*[¥￥]?\s*\d+"
            r"|\d+\s*元\s*/\s*(?:小时|天|班)"
        ),
        "allow_negated": False,
    },
    {
        "id": "placeholder",
        "why": "unfinished placeholder text",
        "pattern": r"(?i)\bTODO\b|\bFIXME\b|lorem\s+ipsum",
        "allow_negated": False,
    },
]

COMPILED = [(r, re.compile(r["pattern"])) for r in RULES]

NEGATION = re.compile(
    r"(?i)\b(?:no|not|never|without|none|neither|nor|cannot|refuse|refuses|excludes?)\b"
    r"|不|无|非|禁|未|零"
)
SENTENCE_BREAK = re.compile(r"[.。;；!?！？\n]")


def _is_negated(line: str, start: int) -> bool:
    """True when the 90 characters before a match sit in a negated clause."""
    window = line[max(0, start - 90) : start]
    cuts = [m.end() for m in SENTENCE_BREAK.finditer(window)]
    if cuts:
        window = window[cuts[-1] :]
    return bool(NEGATION.search(window))


def scan_text(text: str, label: str) -> list[dict]:
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for rule, regex in COMPILED:
            for match in regex.finditer(line):
                if rule["allow_negated"] and _is_negated(line, match.start()):
                    continue
                findings.append(
                    {
                        "rule": rule["id"],
                        "why": rule["why"],
                        "file": label,
                        "line": lineno,
                        "match": match.group(0)[:120],
                    }
                )
    return findings


def iter_files(paths: list[Path]):
    for path in paths:
        if path.is_file():
            yield path
            continue
        for child in sorted(path.rglob("*")):
            if not child.is_file() or child.suffix.lower() not in TEXT_SUFFIXES:
                continue
            if EXCLUDE_PARTS & set(child.parts):
                continue
            rel = child.relative_to(ROOT).as_posix() if ROOT in child.parents else child.name
            if rel in EXCLUDE_FILES or rel.startswith("tests/"):
                continue
            yield child


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Scan this repository for compliance red-line violations.")
    parser.add_argument("paths", nargs="*", help="files or directories (default: repo root)")
    parser.add_argument("--quiet", action="store_true", help="print nothing unless a violation is found")
    args = parser.parse_args(argv)

    targets = [Path(p) for p in args.paths] or [ROOT]
    findings: list[dict] = []
    scanned = 0
    for path in iter_files(targets):
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        scanned += 1
        rel = path.relative_to(ROOT).as_posix() if ROOT in path.parents else str(path)
        findings.extend(scan_text(text, rel))

    if findings:
        print(f"FAIL — {len(findings)} compliance violation(s) across {scanned} file(s):\n")
        for item in findings:
            print(f"  {item['file']}:{item['line']}  [{item['rule']}] {item['why']}")
            print(f"      {item['match']!r}")
        return 1

    if not args.quiet:
        print(f"PASS — 0 compliance violations across {scanned} file(s) ({len(RULES)} rules).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
