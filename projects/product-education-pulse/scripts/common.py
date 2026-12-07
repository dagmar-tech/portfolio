"""Shared CSV loading, validation, date, and JSON helpers."""
import csv
import json
from datetime import date, datetime
from pathlib import Path

SCHEMAS = {
    "releases.csv": ["release_id", "release_date", "release_name", "feature_id", "change_type", "change_summary"],
    "documentation.csv": ["doc_id", "title", "feature_id", "doc_type", "status", "last_modified_at", "last_verified_at", "owner"],
    "support_tickets.csv": ["ticket_id", "created_at", "feature_id", "topic", "category", "resolution_status", "question_summary"],
    "education_assets.csv": ["asset_id", "title", "feature_id", "asset_type", "status", "last_verified_at"],
}

def parse_date(value):
    if not value:
        return None
    return date.fromisoformat(value)

def load_csv(data_dir, filename):
    path = Path(data_dir) / filename
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))

def load_all(data_dir):
    return {name: load_csv(data_dir, name) for name in SCHEMAS}

def month_bounds(month):
    parsed = datetime.strptime(month, "%Y-%m").date()
    start = parsed.replace(day=1)
    if start.month == 12:
        next_month = date(start.year + 1, 1, 1)
    else:
        next_month = date(start.year, start.month + 1, 1)
    return start, next_month

def in_range(value, start, end_exclusive):
    d = parse_date(value)
    return d is not None and start <= d < end_exclusive

def write_json(path, payload):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def pct(numerator, denominator):
    return round((numerator / denominator) * 100, 1) if denominator else None
