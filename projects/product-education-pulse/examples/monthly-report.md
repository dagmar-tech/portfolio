# Monthly Product Education Report — October 2026

> **DRAFT — HUMAN REVIEW REQUIRED**

## Executive summary

The October sample shows a mixed picture. Two of the three released features have at least one published documentation item. One feature has documentation verified within the defined seven-calendar-day window, and one feature has a published education asset in the supplied inventory. These findings point to follow-up work on verification and supporting learning materials; they do not establish whether customers have successfully learned the new functionality.

## Release and content coverage

- **Releases shipped:** 3.
- **Released features:** 3.
- **Published documentation coverage:** 2/3 (66.7%).
- **Documentation verified within seven calendar days:** 1/3 (33.3%).
- **Published education-asset coverage:** 1/3 (33.3%).

The recording-retention change has no published guide in the inventory; its current guide is still marked as a draft. The analytics article is published, but its verification date falls outside the seven-day post-release window. The routing feature has published documentation and a published walkthrough.

## Customer questions

The sample contains 16 how-to tickets in October, compared with 9 in September. The largest October topic is **Routing rule setup** (8 tickets).

These are ticket counts, not unique-customer counts. The data does not establish whether the questions were caused by a release or by missing documentation.

## Potential knowledge gaps

- Recording-retention questions appear in the sample while the related guide and education asset remain drafts. This is a clear content-readiness follow-up.
- Analytics questions cover saved views and dashboard filters. The documentation exists, but its verification timing should be reviewed.
- Routing questions continue to appear despite published guides and learning assets. This may warrant checking whether the content is discoverable and sufficiently clear; the ticket data alone cannot establish the reason.

## Recommended priorities

| Priority | Evidence | Recommended action | Suggested owner |
|---|---|---|---|
| High | Recording-retention guide and asset are drafts; related how-to tickets are present. | Confirm product behaviour and publish a verified guide before promoting the setting. | Product + Documentation |
| Medium | Analytics article verification is outside the defined seven-day window. | Recheck the article against the current filters and saved-view behaviour. | Documentation |
| Medium | Routing questions continue despite published content. | Review search terms, article entry points, and the walkthrough for clarity. | Support + Product Education |

## Data limitations

- The dataset is synthetic and small; findings are illustrative, not statistically representative.
- Ticket volume does not measure comprehension, adoption, or customer satisfaction.
- Ticket-feature mapping is supplied in the source data and may not capture every relationship.
- No product usage or learning-outcome data is included.

## Verified metrics

```json
{
  "mode": "monthly",
  "reporting_month": "2026-10",
  "comparison_month": "2026-09",
  "releases_shipped": 3,
  "released_feature_count": 3,
  "published_documentation": {
    "features_covered": 2,
    "coverage_pct": 66.7,
    "features_without_published_docs": [
      "F-RECORDING"
    ]
  },
  "documentation_verification_within_7_days": {
    "features_verified": 1,
    "coverage_pct": 33.3,
    "features_not_verified_within_7_days": [
      "F-ANALYTICS",
      "F-RECORDING"
    ],
    "window_definition": "release date through release date + 6 calendar days, inclusive"
  },
  "published_education_assets": {
    "features_covered": 1,
    "coverage_pct": 33.3,
    "features_without_published_assets": [
      "F-ANALYTICS",
      "F-RECORDING"
    ]
  },
  "support_questions": {
    "all_tickets_current_month": 19,
    "how_to_tickets_current_month": 16,
    "how_to_tickets_previous_month": 9,
    "how_to_month_over_month_change": {
      "current_month_count": 16,
      "previous_month_count": 9,
      "change": 7,
      "change_pct": 77.8
    },
    "top_topics": [
      {
        "topic": "Routing rule setup",
        "ticket_count": 8
      },
      {
        "topic": "Recording retention settings",
        "ticket_count": 5
      },
      {
        "topic": "Dashboard filters",
        "ticket_count": 3
      },
      {
        "topic": "Saved analytics views",
        "ticket_count": 3
      }
    ],
    "topic_counts_are_ticket_counts": true
  },
  "limitations": [
    "Ticket volume does not establish customer comprehension, adoption, or root cause.",
    "A ticket is not attributed to a release unless the source data explicitly links it.",
    "Coverage is based on feature mappings and published status in the supplied inventory."
  ]
}
```

## Human review status

Pending review.
