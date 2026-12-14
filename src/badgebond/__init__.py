"""badgebond - README badge count vs collected test count bond.

Zero dependency. Distinct detector; shared evidence-first report core.
Every finding carries source, line, rule id and a truncated raw evidence line.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from ._core import (SEVERITIES, SEV_ORDER, Finding, Report, Rule, build_report,
                    make, passes, render_json, render_text)

RULES: tuple[Rule, ...] = (
    Rule("BB001", 'badge count mismatch', "critical", 'badge number differs from collected test count'),
    Rule("BB002", 'no badge found', "high", 'README has no tests badge to bond'),
    Rule("BB003", 'no collected count', "high", 'collect output has no parseable test count'),
    Rule("BB004", 'non-brightgreen badge', "low", 'badge color is not passing green'),
)
RULE_BY_ID = {r.id: r for r in RULES}


_BADGE_RE = re.compile(r"tests[-: ](\d+)", re.I)
_COLLECT_RE = re.compile(r"(\d+)\s+tests?\s+collected|collected\s+(\d+)", re.I)


def audit_files(readme_path: str, collect_path: str) -> Report:
    try:
        readme = Path(readme_path).read_text(encoding="utf-8")
        collect = Path(collect_path).read_text(encoding="utf-8")
    except OSError as exc:
        r = Report()
        r.errors.append(str(exc))
        return r
    findings = []
    badge_line = 0
    badge_num = None
    for i, raw in enumerate(readme.splitlines(), 1):
        m = _BADGE_RE.search(raw)
        if m:
            badge_line, badge_num = i, int(m.group(1))
            if "brightgreen" not in raw and "passing" not in raw:
                findings.append(make(RULE_BY_ID, "README.md", i, "BB004", raw.strip()[:120]))
            break
    if badge_num is None:
        findings.append(make(RULE_BY_ID, "README.md", 1, "BB002", "no tests badge"))
    cm = _COLLECT_RE.search(collect)
    if not cm:
        findings.append(make(RULE_BY_ID, "collect.txt", 1, "BB003", "no collected count"))
    elif badge_num is not None:
        collected = int(cm.group(1) or cm.group(2))
        if collected != badge_num:
            findings.append(make(RULE_BY_ID, "README.md", badge_line, "BB001",
                                 f"badge={badge_num} collected={collected}"))
    return build_report(findings, scanned=len(readme.splitlines()))


def audit_file(path, *extra):
    report = Report()
    report.errors.append("this tool needs two inputs; call audit_files(first, second)")
    return report
