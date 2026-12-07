#!/usr/bin/env python3
"""Validate the four required Product Education Pulse CSV inputs."""
import argparse
import sys
from pathlib import Path
from common import SCHEMAS, load_csv, parse_date

DATE_FIELDS = {
    "releases.csv": ["release_date"],
    "documentation.csv": ["last_modified_at", "last_verified_at"],
    "support_tickets.csv": ["created_at"],
    "education_assets.csv": ["last_verified_at"],
}
UNIQUE_ID_FIELDS = {
    "releases.csv": [],
    "documentation.csv": ["doc_id"],
    "support_tickets.csv": ["ticket_id"],
    "education_assets.csv": ["asset_id"],
}
ALLOWED = {
    ("releases.csv", "change_type"): {"minor", "behavior_change", "major"},
    ("documentation.csv", "status"): {"published", "draft", "archived"},
    ("support_tickets.csv", "category"): {"how_to", "bug", "billing", "other"},
    ("support_tickets.csv", "resolution_status"): {"resolved", "open", "escalated"},
    ("education_assets.csv", "status"): {"published", "draft", "archived"},
    ("education_assets.csv", "asset_type"): {"tutorial", "video", "interactive_demo", "onboarding_guide"},
}

def validate(data_dir):
    errors, warnings, tables = [], [], {}
    for filename, required_columns in SCHEMAS.items():
        path = Path(data_dir) / filename
        if not path.exists():
            errors.append(f"Missing required file: {filename}")
            continue
        try:
            rows = load_csv(data_dir, filename)
        except Exception as exc:
            errors.append(f"Could not read {filename}: {exc}")
            continue
        tables[filename] = rows
        with path.open("r", encoding="utf-8-sig") as f:
            import csv
            headers = next(csv.reader(f), [])
        missing = [c for c in required_columns if c not in headers]
        if missing:
            errors.append(f"{filename}: missing columns: {', '.join(missing)}")
            continue
        if not rows:
            warnings.append(f"{filename}: contains no data rows")
        for idx, row in enumerate(rows, start=2):
            for col in required_columns:
                if col not in ("last_modified_at", "last_verified_at", "owner", "feature_id") and not (row.get(col) or "").strip():
                    errors.append(f"{filename}:{idx}: required value missing in {col}")
            for col in DATE_FIELDS.get(filename, []):
                value = (row.get(col) or "").strip()
                if value:
                    try:
                        parse_date(value)
                    except ValueError:
                        errors.append(f"{filename}:{idx}: invalid ISO date in {col}: {value}")
            for col in UNIQUE_ID_FIELDS.get(filename, []):
                if (row.get(col) or "").strip() == "" and col != "feature_id":
                    errors.append(f"{filename}:{idx}: empty identifier {col}")
            for (file_key, col), allowed in ALLOWED.items():
                if file_key == filename and (row.get(col) or "") not in allowed:
                    errors.append(f"{filename}:{idx}: invalid {col} value {row.get(col)!r}; expected one of {sorted(allowed)}")
        for col in UNIQUE_ID_FIELDS.get(filename, []):
            values = [r.get(col, "") for r in rows if r.get(col, "")]
            if col != "release_id" and len(values) != len(set(values)):
                warnings.append(f"{filename}: duplicate values found in {col}")
        if filename in ("documentation.csv", "education_assets.csv"):
            for row in rows:
                if row.get("status") == "published" and not row.get("last_verified_at"):
                    warnings.append(f"{filename}: at least one published record has no verification date")
                    break
    return errors, warnings, tables

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default="data")
    args = parser.parse_args()
    errors, warnings, tables = validate(args.data_dir)
    print(f"Files checked: {len(tables)}/4")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    for item in errors:
        print(f"ERROR: {item}")
    for item in warnings:
        print(f"WARNING: {item}")
    if errors:
        sys.exit(1)
    print("Input validation passed.")
if __name__ == "__main__":
    main()
