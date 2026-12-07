#!/usr/bin/env python3
"""Validate that a report's embedded verified_metrics JSON matches source metrics."""
import argparse
import json
import re
import sys
from pathlib import Path

PATTERN = re.compile(r"## Verified metrics\s*```json\s*(\{.*?\})\s*```", re.S)

def validate(report_path, metrics_path):
    report = Path(report_path).read_text(encoding="utf-8")
    expected = json.loads(Path(metrics_path).read_text(encoding="utf-8"))
    match = PATTERN.search(report)
    if not match:
        return ["Missing '## Verified metrics' section with a fenced JSON object."]
    try:
        actual = json.loads(match.group(1))
    except json.JSONDecodeError as exc:
        return [f"Embedded verified_metrics block is invalid JSON: {exc}"]
    if actual != expected:
        return ["Embedded verified_metrics JSON does not exactly match the calculation output."]
    issues = []
    if "DRAFT" not in report.upper():
        issues.append("Report must remain marked as DRAFT until human approval.")
    if "Data limitations" not in report and "Unknowns and dependencies" not in report:
        issues.append("Report must include a data limitations or unknowns section.")
    return issues

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", required=True)
    parser.add_argument("--metrics", required=True)
    args = parser.parse_args()
    issues = validate(args.report, args.metrics)
    if issues:
        for issue in issues:
            print(f"ERROR: {issue}")
        sys.exit(1)
    print("Report validation passed: embedded metrics match calculation output.")
if __name__ == "__main__":
    main()
