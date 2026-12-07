#!/usr/bin/env python3
"""Calculate Product Education Pulse metrics deterministically."""
import argparse
from collections import Counter, defaultdict
from datetime import timedelta
from pathlib import Path
import sys
from common import load_all, month_bounds, parse_date, pct, write_json

def month_rows(rows, field, start, end):
    return [r for r in rows if r.get(field) and start <= parse_date(r[field]) < end]

def monthly(data_dir, month):
    data = load_all(data_dir)
    start, end = month_bounds(month)
    prev_start = (start - timedelta(days=1)).replace(day=1)
    releases = month_rows(data["releases.csv"], "release_date", start, end)
    feature_release_dates = {}
    for r in releases:
        feature_release_dates[r["feature_id"]] = min(
            parse_date(r["release_date"]),
            feature_release_dates.get(r["feature_id"], parse_date(r["release_date"]))
        )
    features = sorted(feature_release_dates)
    docs = data["documentation.csv"]
    assets = data["education_assets.csv"]

    published_docs_by_feature = defaultdict(list)
    for d in docs:
        if d["status"] == "published":
            published_docs_by_feature[d["feature_id"]].append(d)
    published_assets_by_feature = defaultdict(list)
    for a in assets:
        if a["status"] == "published":
            published_assets_by_feature[a["feature_id"]].append(a)

    docs_covered = [f for f in features if published_docs_by_feature[f]]
    verified_features = []
    for feature in features:
        release_date = feature_release_dates[feature]
        verified = False
        for doc in published_docs_by_feature[feature]:
            verified_at = parse_date(doc.get("last_verified_at", ""))
            if verified_at and release_date <= verified_at <= release_date + timedelta(days=6):
                verified = True
        if verified:
            verified_features.append(feature)
    assets_covered = [f for f in features if published_assets_by_feature[f]]

    tickets_current = month_rows(data["support_tickets.csv"], "created_at", start, end)
    tickets_previous = month_rows(data["support_tickets.csv"], "created_at", prev_start, start)
    howto_current = [t for t in tickets_current if t["category"] == "how_to"]
    howto_previous = [t for t in tickets_previous if t["category"] == "how_to"]
    topic_counts = Counter(t["topic"] for t in tickets_current)
    topics = [{"topic": k, "ticket_count": v} for k, v in sorted(topic_counts.items(), key=lambda x: (-x[1], x[0]))]

    trend = None
    if tickets_current or tickets_previous:
        trend = {
            "current_month_count": len(howto_current),
            "previous_month_count": len(howto_previous),
            "change": len(howto_current) - len(howto_previous),
            "change_pct": pct(len(howto_current) - len(howto_previous), len(howto_previous))
        }

    return {
        "mode": "monthly",
        "reporting_month": month,
        "comparison_month": prev_start.strftime("%Y-%m"),
        "releases_shipped": len({r["release_id"] for r in releases}),
        "released_feature_count": len(features),
        "published_documentation": {
            "features_covered": len(docs_covered),
            "coverage_pct": pct(len(docs_covered), len(features)),
            "features_without_published_docs": [f for f in features if f not in docs_covered]
        },
        "documentation_verification_within_7_days": {
            "features_verified": len(verified_features),
            "coverage_pct": pct(len(verified_features), len(features)),
            "features_not_verified_within_7_days": [f for f in features if f not in verified_features],
            "window_definition": "release date through release date + 6 calendar days, inclusive"
        },
        "published_education_assets": {
            "features_covered": len(assets_covered),
            "coverage_pct": pct(len(assets_covered), len(features)),
            "features_without_published_assets": [f for f in features if f not in assets_covered]
        },
        "support_questions": {
            "all_tickets_current_month": len(tickets_current),
            "how_to_tickets_current_month": len(howto_current),
            "how_to_tickets_previous_month": len(howto_previous),
            "how_to_month_over_month_change": trend,
            "top_topics": topics[:10],
            "topic_counts_are_ticket_counts": True
        },
        "limitations": [
            "Ticket volume does not establish customer comprehension, adoption, or root cause.",
            "A ticket is not attributed to a release unless the source data explicitly links it.",
            "Coverage is based on feature mappings and published status in the supplied inventory."
        ]
    }

def release_review(data_dir, release_id):
    data = load_all(data_dir)
    release_rows = [r for r in data["releases.csv"] if r["release_id"] == release_id]
    if not release_rows:
        raise ValueError(f"Release ID not found: {release_id}")
    release_date = min(parse_date(r["release_date"]) for r in release_rows)
    release_name = release_rows[0]["release_name"]
    features = sorted({r["feature_id"] for r in release_rows})
    docs = data["documentation.csv"]
    assets = data["education_assets.csv"]
    tickets = data["support_tickets.csv"]
    feature_results = []
    for feature in features:
        feature_docs = [d for d in docs if d["feature_id"] == feature and d["status"] == "published"]
        feature_assets = [a for a in assets if a["feature_id"] == feature and a["status"] == "published"]
        verified_docs = []
        for doc in feature_docs:
            verified_at = parse_date(doc.get("last_verified_at", ""))
            if verified_at and release_date <= verified_at <= release_date + timedelta(days=6):
                verified_docs.append(doc["doc_id"])
        ticket_start = release_date
        ticket_end = release_date + timedelta(days=14)
        feature_tickets = [
            t for t in tickets
            if t.get("feature_id") == feature and t["category"] == "how_to"
            and ticket_start <= parse_date(t["created_at"]) < ticket_end
        ]
        feature_results.append({
            "feature_id": feature,
            "published_documentation": [{"doc_id": d["doc_id"], "title": d["title"], "last_verified_at": d["last_verified_at"]} for d in feature_docs],
            "published_documentation_count": len(feature_docs),
            "verified_document_ids_within_7_days": verified_docs,
            "verified_within_7_days": bool(verified_docs),
            "published_education_assets": [{"asset_id": a["asset_id"], "title": a["title"], "asset_type": a["asset_type"]} for a in feature_assets],
            "published_education_asset_count": len(feature_assets),
            "how_to_tickets_in_14_day_window": len(feature_tickets),
            "ticket_window": f"{ticket_start.isoformat()} through {(ticket_end - timedelta(days=1)).isoformat()}"
        })
    return {
        "mode": "release",
        "release_id": release_id,
        "release_name": release_name,
        "release_date": release_date.isoformat(),
        "change_types": sorted({r["change_type"] for r in release_rows}),
        "change_summaries": sorted({r["change_summary"] for r in release_rows}),
        "features": feature_results,
        "limitations": [
            "Ticket counts are associated with features and a time window; they do not prove the release caused the questions.",
            "Only published content is counted as customer-facing coverage.",
            "A missing verification date is treated as unknown, not verified."
        ]
    }

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="mode", required=True)
    p_month = sub.add_parser("monthly")
    p_month.add_argument("--data-dir", default="data")
    p_month.add_argument("--month", required=True)
    p_month.add_argument("--output", required=True)
    p_release = sub.add_parser("release")
    p_release.add_argument("--data-dir", default="data")
    p_release.add_argument("--release-id", required=True)
    p_release.add_argument("--output", required=True)
    args = parser.parse_args()
    try:
        if args.mode == "monthly":
            payload = monthly(args.data_dir, args.month)
        else:
            payload = release_review(args.data_dir, args.release_id)
        write_json(args.output, payload)
        print(f"Metrics written to {args.output}")
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
if __name__ == "__main__":
    main()
