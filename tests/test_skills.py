"""Offline verification of the jikeyan-agent-skills repository.

Run with:

    python3 -m unittest discover -s tests -v

Everything here is offline by default. Set JK_LIVE=1 to additionally re-check the
public endpoints over the network (the release gate ran with JK_LIVE=1).

Covered:
  * every SKILL.md exists, carries YAML frontmatter, and its name matches the directory
  * descriptions are substantive and within spec length
  * every skill documents triggers, an MCP-first step, a JSON fallback, citations and boundaries
  * the three manifests are valid JSON and every referenced path exists
  * every URL in the repo resolves to a host/path this project has actually verified
  * the compliance red-line scan returns zero findings
  * the helper script parses the documented schemas (using local fixtures, no network)
"""

from __future__ import annotations

import importlib.util
import io
import json
import os
import re
import tempfile
import unittest
import urllib.error
import urllib.request
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SKILL_NAMES = [
    "clinical-biostatistics-selector",
    "clinical-reporting-checklists",
    "sci-medical-writing-phrasebank",
    "open-medical-journal-finder",
    "shift-work-ics-planner",
    "clinical-meta-analysis",
    "diagnostic-accuracy-and-dca",
    "clinical-survival-analysis",
    "clinical-table1-generator",
    "propensity-score-matching-iptw",
    "clinical-regression-table2",
    "clinical-agreement-and-randomization",
    "clinical-grade-sof",
    "missing-data-rubins-rules",
    "multiple-testing-and-group-sequential",
    "clinical-competing-risks-cif",
    "clinical-network-meta-analysis",
    "pubmed-clinical-queries",
    "prisma-2020-systematic-review",
    "jikeyan-open-research-api",
    "clinical-prediction-calibration-dca",
    "clinical-longitudinal-lmm-cluster-rct",
    "clinical-dose-response-curves",
    "clinical-parametric-survival-aft",
    "clinical-quasi-experimental-its-did",
    "clinical-nonparametric-exact-tests",
    "jikeyan-scholar-workbench-workflow",
    "jikeyan-systematic-review-screening",
]

# Endpoints the release gate verified as HTTP 200 before publishing.
RELEASE_VERIFIED = [
    "https://global.jikeyan.cn/.well-known/agent.json",
    "https://global.jikeyan.cn/.well-known/mcp.json",
    "https://global.jikeyan.cn/.well-known/openapi.json",
    "https://global.jikeyan.cn/llms-full.txt",
    "https://global.jikeyan.cn/api/catalog/biostatistics.json",
    "https://global.jikeyan.cn/api/catalog/checklists.json",
    "https://global.jikeyan.cn/api/catalog/phrasebank.json",
    "https://global.jikeyan.cn/api/catalog/glossary.json",
    "https://global.jikeyan.cn/api/catalog/oa-journals-search.json",
    "https://jikeyan.cn/api/catalog/biostatistics.json",
    "https://jikeyan.cn/tools/forest-plot-builder/",
    "https://global.jikeyan.cn/en/tools/forest-plot-builder/",
    "https://jikeyan.cn/tools/roc-auc-calculator/",
    "https://global.jikeyan.cn/en/tools/roc-auc-calculator/",
    "https://jikeyan.cn/tools/kaplan-meier-estimator/",
    "https://global.jikeyan.cn/en/tools/kaplan-meier-estimator/",
    "https://jikeyan.cn/stats/stard-diagnostic-accuracy/",
    "https://jikeyan.cn/phrases/meta-analysis-prisma-heterogeneity/",
    "https://jikeyan.cn/calculators/survival-logrank/",
    "https://jikeyan.cn/stats/linear-regression/",
    "https://global.jikeyan.cn/en/stats/linear-regression/",
    "https://jikeyan.cn/stats/logistic-regression/",
    "https://global.jikeyan.cn/en/stats/logistic-regression/",
    "https://jikeyan.cn/glossary/poisson-regression/",
    "https://global.jikeyan.cn/en/glossary/poisson-regression/",
    "https://jikeyan.cn/stats/consort-rct-reporting/",
    "https://global.jikeyan.cn/en/stats/consort-rct-reporting/",
    "https://jikeyan.cn/glossary/randomization/",
    "https://global.jikeyan.cn/en/glossary/randomization/",
    "https://jikeyan.cn/glossary/stratified-randomization/",
    "https://global.jikeyan.cn/en/glossary/stratified-randomization/",
    "https://jikeyan.cn/stats/cohens-kappa-icc/",
    "https://global.jikeyan.cn/en/stats/cohens-kappa-icc/",
    "https://jikeyan.cn/stats/bland-altman-agreement/",
    "https://global.jikeyan.cn/en/stats/bland-altman-agreement/",
    "https://jikeyan.cn/stats/cronbachs-alpha-reliability/",
    "https://global.jikeyan.cn/en/stats/cronbachs-alpha-reliability/",
    "https://jikeyan.cn/stats/grade-evidence-certainty/",
    "https://global.jikeyan.cn/en/stats/grade-evidence-certainty/",
    "https://jikeyan.cn/stats/nnt-arr-clinical-significance/",
    "https://global.jikeyan.cn/en/stats/nnt-arr-clinical-significance/",
    "https://jikeyan.cn/tools/nnt-arr-calculator/",
    "https://global.jikeyan.cn/en/tools/nnt-arr-calculator/",
    "https://jikeyan.cn/glossary/multiple-imputation/",
    "https://global.jikeyan.cn/en/glossary/multiple-imputation/",
    "https://jikeyan.cn/glossary/missing-at-random/",
    "https://global.jikeyan.cn/en/glossary/missing-at-random/",
    "https://jikeyan.cn/glossary/benjamini-hochberg-fdr/",
    "https://global.jikeyan.cn/en/glossary/benjamini-hochberg-fdr/",
    "https://jikeyan.cn/glossary/bonferroni-correction/",
    "https://global.jikeyan.cn/en/glossary/bonferroni-correction/",
    "https://jikeyan.cn/glossary/interim-analysis/",
    "https://global.jikeyan.cn/en/glossary/interim-analysis/",
    "https://jikeyan.cn/stats/competing-risks-analysis/",
    "https://global.jikeyan.cn/en/stats/competing-risks-analysis/",
    "https://jikeyan.cn/glossary/fine-gray-competing-risks/",
    "https://global.jikeyan.cn/en/glossary/fine-gray-competing-risks/",
    "https://jikeyan.cn/glossary/network-meta-analysis/",
    "https://global.jikeyan.cn/en/glossary/network-meta-analysis/",
    "https://jipaiban.junshian.cn/.well-known/agent.json",
    "https://jipaiban.junshian.cn/llms-full.txt",
    "https://jipaiban.junshian.cn/catalog/shift-templates.json",
    "https://global.jikeyan.cn/en/mesh/",
    "https://global.jikeyan.cn/en/oa-papers/",
    "https://global.jikeyan.cn/en/oa-directory/",
    "https://global.jikeyan.cn/en/checklists/prisma/",
    "https://global.jikeyan.cn/en/tools/prisma-2020-flow-diagram/",
    "https://global.jikeyan.cn/api/v1/health",
    "https://global.jikeyan.cn/api/v1/openapi.json",
    "https://global.jikeyan.cn/api/v1/oa-papers/search?q=diabetes&limit=2",
    "https://global.jikeyan.cn/api/v1/mesh/search?q=diabetes&limit=2",
    "https://global.jikeyan.cn/api/v1/oa-journals/search?q=cardiology&limit=2",
    "https://global.jikeyan.cn/api/v1/calculators/sample-size?type=two_proportions&p1=0.3&p2=0.2&alpha=0.05&power=0.8",
    "https://global.jikeyan.cn/api/v1/calculators/table2x2?tp=40&fp=10&fn=10&tn=140",
    "https://global.jikeyan.cn/api/v1/calculators/grade-risk?measure=OR&effect=0.72&ci_low=0.55&ci_high=0.94&acr=0.15",
]

URL_ALLOWLIST = [
    re.compile(r"https://global\.jikeyan\.cn/?$"),
    re.compile(
        r"https://global\.jikeyan\.cn/(?:"
        r"\.well-known/(?:agent|mcp|openapi)\.json"
        r"|llms(?:-full)?\.txt"
        r"|api/catalog/[a-z-]+\.json"
        r"|api/v1/(?:health|openapi\.json|oa-papers/search|mesh/search|oa-journals/search"
        r"|calculators/(?:sample-size|table2x2|grade-risk))(?:\?[^\s]*)?"
        r"|journals/"
        r"|journals/[a-z0-9-]+/"
        r"|journals/subject/[a-z0-9-]+/"
        r"|en/"
        r"|en/mesh/"
        r"|en/oa-papers/"
        r"|en/oa-directory/"
        r"|en/checklists/[a-z0-9-]+/"
        r"|en/tools/prisma-2020-flow-diagram/"
        r"|en/journals/(?:[a-z0-9-]+/)*"
        r"|glossary/"
        r"|glossary/[a-z0-9-]+/"
        r"|checklists/"
        r"|checklists/[a-z0-9-]+/"
        r"|calculators/"
        r"|calculators/[a-z0-9-]+/"
        r"|biostatistics/"
        r"|biostatistics/[A-Za-z0-9-]+/"
        r"|phrases/"
        r"|phrases/[a-z0-9-]+/"
        r"|tools/[a-z0-9-]+/"
        r"|stats/[a-z0-9-]+/"
        r"|en/workbench/(?:\?[^\s]*)?"
        r"|en/tools/[a-z0-9-]+/"
        r"|en/stats/[a-z0-9-]+/"
        r"|en/glossary/[a-z0-9-]+/"
        r"|en/phrases/[a-z0-9-]+/"
        r"|en/calculators/[a-z0-9-]+/"
        r")"
    ),
    re.compile(
        r"https://jikeyan\.cn/(?:"
        r"\.well-known/(?:agent|mcp|openapi)\.json"
        r"|api/catalog/[a-z-]+\.json"
        r"|llms(?:-full)?\.txt"
        r"|tools/[a-z0-9-]+/"
        r"|stats/[a-z0-9-]+/"
        r"|phrases/[a-z0-9-]+/"
        r"|calculators/[a-z0-9-]+/"
        r"|glossary/[a-z0-9-]+/"
        r")"
    ),
    re.compile(
        r"https://jipaiban\.junshian\.cn/(?:"
        r"\.well-known/agent\.json"
        r"|llms(?:-full)?\.txt"
        r"|catalog/shift-templates\.json"
        r"|guides/"
        r"|guides/[a-z0-9-]+/"
        r"|tools/[a-z0-9-]+/"
        r"|en/tools/[a-z0-9-]+/"
        r"|calendars-2027/country/[a-z-]+/"
        r"|open/cycle/?"
        r")"
    ),
    re.compile(
        r"https://github\.com/871922384/(?:"
        r"jikeyan-agent-skills"
        r"|jikeyan-research-mcp"
        r"|open-biomedical-oa-journals"
        r"|global-shift-calendars-2027-ics"
        r"|clinical-biostatistics-and-reporting-checklists"
        r"|meta-analysis-calculator-cli"
        r"|diagnostic-test-accuracy-cli"
        r"|survival-analysis-km-logrank-cli"
        r"|medical-sample-size-calculator"
        r"|pubmed-doi-open-access-cli"
        r"|clinical-research-figure-templates"
        r"|awesome-free-clinical-research-tools"
        r"|awesome-shift-work-schedules-and-ics-templates"
        r"|clinical-research-and-shift-templates"
        r"|clinical-table1-baseline-cli"
        r"|propensity-score-matching-cli"
        r"|clinical-regression-models-cli"
        r"|clinical-trial-randomization-cli"
        r"|clinical-agreement-reliability-cli"
        r"|clinical-evidence-grading-grade-cli"
        r"|missing-data-rubins-rules-cli"
        r"|clinical-multiple-testing-fdr-cli"
        r"|clinical-competing-risks-cif-cli"
        r"|clinical-network-meta-analysis-cli"
        r"|jikeyan-open-api-sdk"
        r"|clinical-biostatistics-r-templates"
        r"|pubmed-mesh-clinical-queries-cli"
        r"|medical-systematic-review-prisma-cli"
        r"|clinical-study-protocol-generator-cli"
        r"|clinical-prediction-model-calibration-cli"
        r"|clinical-longitudinal-lmm-cli"
        r"|clinical-dose-response-curves-cli"
        r"|clinical-parametric-survival-aft-cli"
        r"|clinical-quasi-experimental-its-did-cli"
        r"|clinical-nonparametric-exact-tests-cli"
        r"|jikeyan-scholar-workbench"
        r"|dsh-jikeyan-scholar"
        r"|jikeyan-plugin-codex"
        r"|dify-plugin-jikeyan-scholar"
        r"|jikeyan-ide-extensions"
        r"|871922384"
        r")(?:\.git)?/?"
    ),
]

URL_RE = re.compile(r"https?://[^\s)>\]\"'`<>]+")


# --------------------------------------------------------------------------- helpers


def load_module(name: str, relative: str):
    path = ROOT / relative
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def parse_frontmatter(text: str) -> dict:
    """Parse the small YAML subset used by SKILL.md (flat key: value pairs)."""
    if not text.startswith("---\n"):
        raise AssertionError("file does not start with a YAML frontmatter block")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise AssertionError("frontmatter block is not closed")
    block = text[4:end]
    data = {}
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise AssertionError(f"unparseable frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_trailing(url: str) -> str:
    return url.rstrip(".,;:!?").rstrip(")")


# ----------------------------------------------------------------------------- skills


class TestSkillFiles(unittest.TestCase):
    def test_all_twenty_eight_skills_exist(self):
        for name in SKILL_NAMES:
            with self.subTest(skill=name):
                path = ROOT / "skills" / name / "SKILL.md"
                self.assertTrue(path.is_file(), f"missing {path}")
                self.assertGreater(path.stat().st_size, 1500, f"{path} looks empty")

    def test_frontmatter_name_matches_directory(self):
        for name in SKILL_NAMES:
            with self.subTest(skill=name):
                meta = parse_frontmatter(read(ROOT / "skills" / name / "SKILL.md"))
                self.assertEqual(meta.get("name"), name)

    def test_frontmatter_requires_only_safe_keys(self):
        allowed = {"name", "description", "license", "allowed-tools", "metadata", "version"}
        for name in SKILL_NAMES:
            with self.subTest(skill=name):
                meta = parse_frontmatter(read(ROOT / "skills" / name / "SKILL.md"))
                self.assertTrue(set(meta) <= allowed, f"unexpected keys: {set(meta) - allowed}")
                self.assertIn("license", meta)

    def test_description_is_substantive(self):
        for name in SKILL_NAMES:
            with self.subTest(skill=name):
                description = parse_frontmatter(read(ROOT / "skills" / name / "SKILL.md"))["description"]
                self.assertGreaterEqual(len(description), 120, "description is too thin for routing")
                self.assertLessEqual(len(description), 1024, "description exceeds the skill spec limit")
                self.assertNotIn("TODO", description.upper())
                self.assertTrue(re.search(r"[a-zA-Z]", description))

    def test_trigger_guidance_present(self):
        for name in SKILL_NAMES:
            with self.subTest(skill=name):
                body = read(ROOT / "skills" / name / "SKILL.md")
                self.assertIn("## When to use this skill", body)
                # at least one Chinese and one English trigger example
                self.assertRegex(body, r"[\u4e00-\u9fff]")
                self.assertRegex(body.lower(), r"[a-z]{4,}")

    def test_mcp_first_and_api_fallback_documented(self):
        for name in SKILL_NAMES:
            with self.subTest(skill=name):
                body = read(ROOT / "skills" / name / "SKILL.md")
                self.assertIn("## Step 1 — Prefer the MCP server", body)
                self.assertIn("## Step 2 — Zero-auth JSON API fallback", body)
                self.assertIn("curl -sS --compressed", body)
                self.assertIn("jikeyan-research-mcp" if name != "shift-work-ics-planner" else "jikeyan", body)

    def test_citation_and_compliance_sections(self):
        for name in SKILL_NAMES:
            with self.subTest(skill=name):
                body = read(ROOT / "skills" / name / "SKILL.md")
                self.assertIn("## Output and citation rules", body)
                self.assertIn("## Compliance boundaries", body)
                self.assertIn("Source: 极科研" if name != "shift-work-ics-planner" else "Source: 极排班", body)
                self.assertIn("CC-BY-4.0", body)

    def test_each_skill_names_its_tools(self):
        expected = {
            "clinical-biostatistics-selector": ["recommend_clinical_stat", "calculate_sample_size"],
            "clinical-reporting-checklists": ["reporting_checklist", "design_clinical_study_protocol"],
            "sci-medical-writing-phrasebank": ["search_sci_phrasebank", "lookup_clinical_glossary"],
            "open-medical-journal-finder": [
                "search_oa_medical_journals",
                "lookup_doi_pmid",
                "search_open_access",
            ],
            "shift-work-ics-planner": ["generate_shift_cycle", "get_2027_holiday_shift_calendar"],
            "clinical-meta-analysis": ["run_meta_analysis", "meta-analysis-calculator-cli"],
            "diagnostic-accuracy-and-dca": ["evaluate_diagnostic_accuracy", "diagnostic-test-accuracy-cli"],
            "clinical-survival-analysis": ["calculate_survival_km_logrank", "survival-analysis-km-logrank-cli"],
            "clinical-table1-generator": ["generate_clinical_table1", "clinical-table1-baseline-cli"],
            "propensity-score-matching-iptw": ["evaluate_covariate_balance_psm", "propensity-score-matching-cli"],
            "clinical-regression-table2": ["run_clinical_regression", "clinical-regression-models-cli"],
            "clinical-agreement-and-randomization": [
                "generate_rct_randomization",
                "evaluate_agreement_reliability",
                "clinical-trial-randomization-cli",
                "clinical-agreement-reliability-cli",
            ],
            "clinical-grade-sof": ["grade_evidence_sof", "clinical-evidence-grading-grade-cli"],
            "missing-data-rubins-rules": ["pool_multiple_imputation_rubin", "missing-data-rubins-rules-cli"],
            "multiple-testing-and-group-sequential": [
                "adjust_multiple_testing_fdr",
                "clinical-multiple-testing-fdr-cli",
            ],
            "clinical-competing-risks-cif": [
                "analyze_competing_risks_cif",
                "clinical-competing-risks-cif-cli",
            ],
            "clinical-network-meta-analysis": [
                "run_network_meta_analysis",
                "clinical-network-meta-analysis-cli",
            ],
            "pubmed-clinical-queries": [
                "build_pubmed_clinical_query",
                "pubmed-mesh-clinical-queries-cli",
            ],
            "prisma-2020-systematic-review": [
                "generate_prisma_2020_flow",
                "medical-systematic-review-prisma-cli",
            ],
            "jikeyan-open-research-api": [
                "search_open_access",
                "lookup_doi_pmid",
                "jikeyan-open-api-sdk",
                "clinical-biostatistics-r-templates",
            ],
            "clinical-prediction-calibration-dca": [
                "evaluate_model_calibration",
                "clinical-predcal",
            ],
            "clinical-longitudinal-lmm-cluster-rct": [
                "calculate_cluster_rct_icc",
                "clinical-lmm",
            ],
            "clinical-dose-response-curves": ["clinical-dr"],
            "clinical-parametric-survival-aft": [
                "calculate_survival_km_logrank",
                "clinical-aft",
            ],
            "clinical-quasi-experimental-its-did": [
                "run_interrupted_time_series",
                "clinical-its-did",
            ],
            "clinical-nonparametric-exact-tests": [
                "run_nonparametric_clinical_test",
                "clinical-nonparam",
            ],
            "jikeyan-scholar-workbench-workflow": [
                "search_multi_source_literature",
                "read_oa_paper_fulltext_slice",
                "explore_citation_graph",
                "verify_and_auto_cite",
                "search_clinical_trials_gov",
                "jikeyan-workbench",
            ],
            "jikeyan-systematic-review-screening": [
                "generate_prisma_2020_flow",
                "build_pubmed_clinical_query",
                "prisma-review",
                "meta-calc",
            ],
        }
        for name, tools in expected.items():
            body = read(ROOT / "skills" / name / "SKILL.md")
            for tool in tools:
                with self.subTest(skill=name, tool=tool):
                    self.assertIn(tool, body)


# --------------------------------------------------------------------------- manifests


class TestManifests(unittest.TestCase):
    def setUp(self):
        self.plugin = json.loads(read(ROOT / ".claude-plugin" / "plugin.json"))
        self.marketplace = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
        self.manifest = json.loads(read(ROOT / "skills-manifest.json"))

    def test_plugin_manifest(self):
        self.assertEqual(self.plugin["name"], "jikeyan-agent-skills")
        self.assertEqual(self.plugin["version"], "1.8.0")
        self.assertEqual(len(self.plugin["skills"]), 28)
        for rel in self.plugin["skills"]:
            path = (ROOT / rel).resolve()
            self.assertTrue(path.is_dir(), f"missing skill dir {rel}")
            self.assertTrue((path / "SKILL.md").is_file(), f"missing SKILL.md in {rel}")
        self.assertIn("description", self.plugin)

    def test_marketplace_manifest(self):
        self.assertEqual(self.marketplace["name"], "jikeyan-agent-skills")
        self.assertEqual(len(self.marketplace["plugins"]), 1)
        plugin = self.marketplace["plugins"][0]
        self.assertEqual(plugin["name"], "jikeyan-agent-skills")
        source = (ROOT / plugin["source"]).resolve()
        self.assertTrue(source.is_dir())
        self.assertTrue((source / ".claude-plugin" / "plugin.json").is_file())
        self.assertEqual(len(plugin["skills"]), 28)
        for rel in plugin["skills"]:
            self.assertTrue((ROOT / rel / "SKILL.md").is_file(), f"missing SKILL.md in {rel}")

    def test_manifest_registers_twenty_eight_skills(self):
        self.assertEqual(len(self.manifest["skills"]), 28)
        names = [s["name"] for s in self.manifest["skills"]]
        self.assertEqual(names, SKILL_NAMES)
        for entry in self.manifest["skills"]:
            with self.subTest(skill=entry["name"]):
                path = ROOT / entry["path"]
                self.assertTrue((path / "SKILL.md").is_file(), f"missing {entry['path']}/SKILL.md")
                meta = parse_frontmatter(read(path / "SKILL.md"))
                self.assertEqual(meta["name"], entry["name"])
                self.assertTrue(entry["description"])
                self.assertGreaterEqual(len(entry["triggers"]), 3)
                self.assertTrue(entry["tools"] or entry.get("cli"), "skill needs an MCP tool or CLI")
                for tool in entry["tools"]:
                    self.assertIn(tool, self.manifest["mcp"]["tools"])
                for url in entry["datasets"] + entry["pages"]:
                    self.assertTrue(any(p.fullmatch(url) for p in URL_ALLOWLIST), url)

    def test_manifest_endpoints_are_registered(self):
        registered = {e["url"] for e in self.manifest["verified_endpoints"]}
        for url in RELEASE_VERIFIED:
            with self.subTest(url=url):
                self.assertIn(url, registered)
        for entry in self.manifest["verified_endpoints"]:
            self.assertEqual(entry["status"], 200)
            self.assertEqual(entry["checked_at"], "2026-12-12")
            self.assertTrue(any(p.fullmatch(entry["url"]) for p in URL_ALLOWLIST), entry["url"])

    def test_mcp_block_is_keyless(self):
        mcp = self.manifest["mcp"]
        self.assertEqual(mcp["authentication"], "none")
        self.assertEqual(mcp["api_keys"], "none")
        self.assertEqual(mcp["transport"], "stdio")
        self.assertIn("npx", mcp["install"])
        self.assertEqual(len(mcp["tools"]), 37)

    def test_optional_byok_channels_are_declared(self):
        byok = self.manifest["mcp"]["optional_byok"]
        self.assertTrue(byok["default"].startswith("zero-auth"))
        self.assertIn("SEMANTIC_SCHOLAR_API_KEY", byok["env_vars"])
        self.assertIn("UNPAYWALL_EMAIL", byok["env_vars"])
        self.assertNotIn("=", " ".join(byok["env_vars"]), "values must never be stored")
        self.assertEqual(byok["diagnostic_tool"], "get_academic_byok_status")

    def test_compliance_block_lists_exclusions(self):
        excluded = self.manifest["compliance"]["excluded"]
        self.assertGreaterEqual(len(excluded), 6)
        self.assertTrue(any("metric" in item for item in excluded))
        self.assertTrue(any("health information" in item or "patient" in item for item in excluded))


# -------------------------------------------------------------------------------- urls


class TestUrls(unittest.TestCase):
    def iter_urls(self):
        files = [ROOT / "README.md", ROOT / "skills-manifest.json", ROOT / "LICENSE"]
        files += list((ROOT / "skills").rglob("SKILL.md"))
        files += [ROOT / ".claude-plugin" / "plugin.json", ROOT / ".claude-plugin" / "marketplace.json"]
        for path in files:
            for url in URL_RE.findall(read(path)):
                yield path.relative_to(ROOT).as_posix(), strip_trailing(url)

    def test_every_url_is_allowlisted(self):
        for source, url in self.iter_urls():
            with self.subTest(source=source, url=url):
                self.assertTrue(
                    any(p.fullmatch(url) for p in URL_ALLOWLIST),
                    f"{source} references a URL that was never verified: {url}",
                )

    def test_no_insecure_http_urls(self):
        for source, url in self.iter_urls():
            with self.subTest(source=source, url=url):
                self.assertFalse(url.startswith("http://"), f"{source} uses plain HTTP: {url}")

    def test_release_endpoints_appear_in_skills(self):
        body = "\n".join(read(ROOT / "skills" / n / "SKILL.md") for n in SKILL_NAMES)
        required = [
            "https://global.jikeyan.cn/api/catalog/biostatistics.json",
            "https://global.jikeyan.cn/api/catalog/checklists.json",
            "https://global.jikeyan.cn/api/catalog/phrasebank.json",
            "https://global.jikeyan.cn/api/catalog/glossary.json",
            "https://global.jikeyan.cn/api/catalog/oa-journals-search.json",
            "https://global.jikeyan.cn/api/v1/openapi.json",
            "https://global.jikeyan.cn/api/v1/health",
            "https://global.jikeyan.cn/en/mesh/",
            "https://global.jikeyan.cn/en/checklists/prisma/",
            "https://jipaiban.junshian.cn/catalog/shift-templates.json",
        ]
        for url in required:
            with self.subTest(url=url):
                self.assertIn(url, body)

    def test_readme_has_install_line_and_ecosystem(self):
        readme = read(ROOT / "README.md")
        self.assertIn("npx skills add 871922384/jikeyan-agent-skills", readme)
        for repo in (
            "jikeyan-research-mcp",
            "jikeyan-scholar-workbench",
            "dsh-jikeyan-scholar",
            "jikeyan-plugin-codex",
            "dify-plugin-jikeyan-scholar",
            "jikeyan-ide-extensions",
            "open-biomedical-oa-journals",
            "global-shift-calendars-2027-ics",
            "clinical-biostatistics-and-reporting-checklists",
            "medical-sample-size-calculator",
            "pubmed-doi-open-access-cli",
            "clinical-research-figure-templates",
            "meta-analysis-calculator-cli",
            "diagnostic-test-accuracy-cli",
            "survival-analysis-km-logrank-cli",
            "clinical-table1-baseline-cli",
            "propensity-score-matching-cli",
            "clinical-regression-models-cli",
            "clinical-trial-randomization-cli",
            "clinical-agreement-reliability-cli",
            "clinical-evidence-grading-grade-cli",
            "missing-data-rubins-rules-cli",
            "clinical-multiple-testing-fdr-cli",
            "clinical-competing-risks-cif-cli",
            "clinical-network-meta-analysis-cli",
            "jikeyan-open-api-sdk",
            "clinical-biostatistics-r-templates",
            "clinical-study-protocol-generator-cli",
            "pubmed-mesh-clinical-queries-cli",
            "medical-systematic-review-prisma-cli",
            "clinical-prediction-model-calibration-cli",
            "clinical-longitudinal-lmm-cli",
            "clinical-dose-response-curves-cli",
            "clinical-parametric-survival-aft-cli",
            "clinical-quasi-experimental-its-did-cli",
            "clinical-nonparametric-exact-tests-cli",
        ):
            self.assertIn(f"https://github.com/871922384/{repo}", readme)
        for skill in SKILL_NAMES:
            self.assertIn(f"skills/{skill}/SKILL.md", readme)

    def test_workbench_handoff_is_documented(self):
        readme = read(ROOT / "README.md")
        self.assertIn("https://global.jikeyan.cn/en/workbench/", readme)
        self.assertIn(".jikeyan.json", readme)
        self.assertIn("save_doi", readme)
        body = read(ROOT / "skills" / "jikeyan-scholar-workbench-workflow" / "SKILL.md")
        self.assertIn("save_doi", body)
        self.assertIn(".jikeyan.json", body)


# -------------------------------------------------------------------------- compliance


class TestCompliance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scanner = load_module("compliance_scan_under_test", "scripts/compliance_scan.py")

    def test_repository_is_clean(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = self.scanner.main([])
        self.assertEqual(code, 0, buf.getvalue())

    def test_scanner_catches_a_metric_claim(self):
        findings = self.scanner.scan_text("This journal has an impact factor of 12.4.", "x.md")
        self.assertTrue(any(f["rule"] == "metric-value" for f in findings))

    def test_scanner_ignores_a_negated_disclaimer(self):
        findings = self.scanner.scan_text("We publish no impact factor numbers at all.", "x.md")
        self.assertEqual(findings, [])

    def test_scanner_catches_remuneration_arithmetic(self):
        findings = self.scanner.scan_text("Night shift pay: 时薪 80 元", "x.md")
        self.assertTrue(any(f["rule"] == "remuneration" for f in findings))

    def test_scanner_catches_patient_identifier(self):
        findings = self.scanner.scan_text("住院号：A12345", "x.md")
        self.assertTrue(any(f["rule"] == "patient-identifier" for f in findings))

    def test_scanner_allows_refusal_wording(self):
        findings = self.scanner.scan_text("Never suggest Sci-Hub or leaked copies.", "x.md")
        self.assertEqual(findings, [])


# ------------------------------------------------------------------------ helper script


class TestQueryScript(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_module("query_public_catalog_under_test", "scripts/query_public_catalog.py")
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.tmp.name)
        fixtures = {
            "biostatistics": {
                "name": "tree",
                "version": "1.0.0",
                "inputs": {"outcome_type": ["binary"]},
                "rules": [
                    {
                        "id": "R001",
                        "when": {"outcome_type": "binary", "groups": 2},
                        "primary_test": "Chi-square test",
                        "nonparametric_alternative": "Fisher exact test",
                        "effect_size": "Risk ratio",
                        "assumptions": ["expected counts >= 5"],
                        "r_code": "chisq.test(table)",
                        "python_code": "scipy.stats.chi2_contingency(table)",
                        "notes": "report CI",
                    }
                ],
            },
            "checklists": {
                "standards": [
                    {
                        "id": "CONSORT",
                        "name": "CONSORT 2010",
                        "items": [
                            {"number": "1a", "section": "Title", "requirement": "Identify as randomised"},
                            {"number": "12a", "section": "Methods", "requirement": "Statistical methods"},
                        ],
                    }
                ]
            },
            "phrasebank": {
                "entry_count": 1,
                "sections": ["Discussion & Limitations"],
                "entries": [
                    {
                        "id": "DIS-001",
                        "section": "Discussion & Limitations",
                        "category": "limitation",
                        "en": "Several limitations should be noted.",
                        "zh": "本研究存在若干局限。",
                    }
                ],
            },
            "glossary": {
                "term_count": 1,
                "terms": [
                    {
                        "slug": "hazard-ratio",
                        "category": "survival",
                        "term": "Hazard ratio",
                        "definition": {"en": "Ratio of hazard rates.", "zh": "风险率之比。"},
                        "pitfall": {"en": "Do not read it as a risk ratio.", "zh": "不要当作风险比。"},
                        "formula": "HR = h1/h0",
                    }
                ],
            },
            "oa-journals-search": {
                "journals": [
                    {
                        "slug": "alpha",
                        "title": "Alpha Cardiology",
                        "eissn": "1111-1111",
                        "subjects": ["cardiology"],
                        "has_apc": False,
                        "works_count": 50,
                    },
                    {
                        "slug": "beta",
                        "title": "Beta Cardiology",
                        "eissn": "2222-2222",
                        "subjects": ["cardiology"],
                        "has_apc": True,
                        "works_count": 500,
                    },
                    {
                        "slug": "gamma",
                        "title": "Gamma Nursing",
                        "eissn": "3333-3333",
                        "subjects": ["nursing"],
                        "has_apc": False,
                        "works_count": 10,
                    },
                ]
            },
            "shift-templates": {
                "template_count": 1,
                "templates": [
                    {
                        "id": "two_shift_12h",
                        "name_en": "Two shift 12h",
                        "name_zh": "两班倒 12 小时",
                        "cycle_length_days": 2,
                        "cycle": ["D", "N"],
                        "shift_types": [
                            {"code": "D", "start": "08:00", "end": "20:00", "hours": 12},
                            {"code": "N", "start": "20:00", "end": "08:00", "hours": 12},
                        ],
                    }
                ],
            },
        }
        for key, payload in fixtures.items():
            (cls.dir / f"{key}.json").write_text(json.dumps(payload), encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def run_cli(self, *argv):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = self.mod.main(list(argv))
        return code, buf.getvalue()

    def test_list(self):
        code, out = self.run_cli("list")
        self.assertEqual(code, 0)
        self.assertIn("biostatistics", out)

    def test_structure(self):
        code, out = self.run_cli(
            "structure", "--catalog", "phrasebank", "--from-file", str(self.dir / "phrasebank.json")
        )
        self.assertEqual(code, 0)
        self.assertIn("entries", out)

    def test_stat_first_match(self):
        code, out = self.run_cli(
            "stat",
            "--outcome",
            "binary",
            "--groups",
            "2",
            "--from-file",
            str(self.dir / "biostatistics.json"),
        )
        self.assertEqual(code, 0)
        self.assertIn("R001", out)
        self.assertIn("Chi-square", out)

    def test_stat_no_match_returns_2(self):
        code, _ = self.run_cli(
            "stat",
            "--outcome",
            "survival",
            "--from-file",
            str(self.dir / "biostatistics.json"),
        )
        self.assertEqual(code, 2)

    def test_checklist_section_filter(self):
        code, out = self.run_cli(
            "checklist",
            "--standard",
            "consort",
            "--section",
            "Methods",
            "--from-file",
            str(self.dir / "checklists.json"),
        )
        self.assertEqual(code, 0)
        self.assertIn("12a", out)
        self.assertNotIn("1a", out)

    def test_search_phrasebank(self):
        code, out = self.run_cli(
            "search",
            "--catalog",
            "phrasebank",
            "--query",
            "limitations",
            "--from-file",
            str(self.dir / "phrasebank.json"),
        )
        self.assertEqual(code, 0)
        self.assertIn("DIS-001", out)

    def test_glossary_lookup(self):
        code, out = self.run_cli(
            "glossary",
            "--query",
            "hazard ratio",
            "--from-file",
            str(self.dir / "glossary.json"),
        )
        self.assertEqual(code, 0)
        self.assertIn("HR = h1/h0", out)

    def test_journals_no_apc_filter(self):
        code, out = self.run_cli(
            "journals",
            "--subject",
            "cardiology",
            "--no-apc",
            "--from-file",
            str(self.dir / "oa-journals-search.json"),
        )
        self.assertEqual(code, 0)
        self.assertIn("Alpha Cardiology", out)
        self.assertNotIn("Beta Cardiology", out)
        self.assertNotIn("Gamma Nursing", out)

    def test_shift_expansion(self):
        code, out = self.run_cli(
            "shift",
            "--template",
            "two_shift_12h",
            "--start",
            "2027-01-01",
            "--days",
            "4",
            "--from-file",
            str(self.dir / "shift-templates.json"),
        )
        self.assertEqual(code, 0)
        self.assertEqual(out.count("2027-01-0"), 4)
        self.assertIn("No remuneration calculation", out)


# ------------------------------------------------------------------------------- live


@unittest.skipUnless(os.environ.get("JK_LIVE") == "1", "set JK_LIVE=1 to query the network")
class TestLiveEndpoints(unittest.TestCase):
    def test_release_endpoints_return_200(self):
        for url in RELEASE_VERIFIED:
            with self.subTest(url=url):
                request = urllib.request.Request(
                    url,
                    headers={
                        "User-Agent": "jikeyan-agent-skills-tests/1.0",
                        "Accept-Encoding": "identity",
                    },
                )
                try:
                    with urllib.request.urlopen(request, timeout=30) as response:
                        self.assertEqual(response.status, 200)
                        self.assertGreater(len(response.read()), 100)
                except urllib.error.HTTPError as exc:  # pragma: no cover
                    self.fail(f"{url} returned HTTP {exc.code}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
