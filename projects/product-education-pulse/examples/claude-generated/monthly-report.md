# Monthly Product Education Report — Acme Voice

> **DRAFT — HUMAN REVIEW REQUIRED**
> Fictional/synthetic data. Not for distribution until a reviewer approves.

## Reporting period

**October 2026** (2026-10-01 to 2026-10-31), compared with September 2026 where data exists.

*Assumption:* no reporting month was specified. October 2026 was chosen because it is the latest month containing releases in `releases.csv` (it was not inferred from today's date). If a different month is intended, the report should be regenerated.

## Executive summary

**Verified (from calculated metrics):**
- Three releases shipped in October, each affecting one distinct feature: Smart Call Routing, Team Analytics, and Call Recording.
- Only **Smart Call Routing** has both a published document verified inside the seven-day window and a published education asset.
- **Call Recording** has no published documentation and no published education asset in the supplied inventory; its only document and asset are drafts.
- **Team Analytics** has a published document, but it was verified outside the seven-day window, and its tutorial is still a draft.
- How-to tickets rose from 9 in September to 16 in October.

**Interpretation (not verified as cause):** the features with the thinnest verified content (Recording, Analytics) also show open how-to tickets, but the data does not show that the content gaps caused the tickets, or that the releases did. Routing has the strongest content coverage and still has the highest how-to ticket count, so ticket volume alone does not point to a content gap.

## Release and content coverage

| Metric | Result | Denominator / window |
|---|---|---|
| Releases shipped | 3 | Distinct `release_id` with release date in Oct 2026 |
| Released features | 3 | Distinct `feature_id` in those releases |
| Published documentation coverage | 2 of 3 features (66.7%) | Released features with ≥1 published doc |
| Documentation verified within 7 days | 1 of 3 features (33.3%) | Release date through release date + 6 days, inclusive |
| Published education-asset coverage | 1 of 3 features (33.3%) | Released features with ≥1 published asset |

**Per-feature view** (from the source records; release dates from `releases.csv`):

| Feature | Release (date) | Published docs | Verified in 7-day window? | Published education asset |
|---|---|---|---|---|
| F-ROUTING | R-2026-101 (2026-10-05), major | DOC-101, DOC-102, DOC-107 | Yes — DOC-101 (10-10) and DOC-107 (10-11) fall in the window; DOC-102 (10-12) does not | EA-001 video, EA-002 interactive demo |
| F-ANALYTICS | R-2026-102 (2026-10-14), behavior change | DOC-103 | No — verified 2026-10-26, after the window closed on 2026-10-20 | None published (EA-003 is a draft, unverified) |
| F-RECORDING | R-2026-103 (2026-10-23), minor | None (DOC-104 is a draft, no verification date) | No | None published (EA-004 is a draft) |

Observation: DOC-103 *was* verified, just late. This is a timing finding under the seven-day rule, not evidence that the content is inaccurate. Likewise, the metric does not show whether the Routing document text is accurate beyond the recorded verification dates.

## Customer questions

- October had 19 tickets in total; 16 were `how_to` (September: 9). That is an increase of 7 tickets (+77.8%).
- Top topics by ticket count (all categories, counted as tickets, not customers): Routing rule setup (8), Recording retention settings (5), Dashboard filters (3), Saved analytics views (3).

**How-to tickets in October by feature** (supplementary descriptive counts from the ticket records, not part of the validated metrics block):

| Feature | How-to tickets | Of which open | Other October tickets |
|---|---|---|---|
| F-ROUTING | 7 | 1 (T-012) | 1 bug (resolved) |
| F-ANALYTICS | 5 | 1 (T-017) | 1 bug (resolved) |
| F-RECORDING | 4 | 2 (T-021, T-024) | 1 `other` (open, T-029; account permissions) |

Caveats on the month-over-month comparison:
- September how-to tickets were all attached to Contacts and Queues, which are different features from October's releases, so the increase compares different feature populations.
- Both months are small samples; a change of 7 tickets should not be treated as a trend.

## Potential knowledge gaps

**Observations (supported by the records):**
1. **Call Recording — content availability gap.** No published doc or asset exists. Four October how-to tickets concern retention settings, two of them still open. Two further how-to tickets on the same topic are dated November (T-025, T-026, both resolved); they are outside this reporting month and are mentioned only as context.
2. **Team Analytics — verification-timing and asset gap.** The published article was verified 12 days after release. The tutorial for saved views is a draft. Five how-to tickets reference dashboard filters or saved views, one still open.
3. **Smart Call Routing — content exists, questions persist.** Published and timely-verified content exists, yet Routing has the most how-to tickets (7). The records do not say whether customers found or used the content.

**Hypotheses (not verified; need investigation):**
- H1: Recording customers may lack a published reference for retention settings. This is plausible given the absence of published content, but the tickets do not state that customers looked for documentation.
- H2: Routing questions (e.g. duplicating a rule) may reflect scenarios not covered by current guides, or discoverability issues. Nothing in the data can confirm either.
- H3: Analytics tickets may be related to the behaviour change, but the data does not link tickets to the release.

## Recommended priorities

| Priority | Evidence | Recommended action | Suggested owner |
|---|---|---|---|
| 1 | F-RECORDING has no published doc or asset; DOC-104 and EA-004 are drafts; 2 open how-to tickets | Review, verify, and publish DOC-104 (or confirm why it is held back); decide whether EA-004 is needed at launch | Nina (DOC-104 owner, per data); Product Education |
| 2 | F-ANALYTICS: DOC-103 verified outside the 7-day window; EA-003 draft; 1 open how-to ticket | Confirm DOC-103 still reflects the filter behaviour change; decide on a publish date for EA-003 | Leo (DOC-103 owner, per data) |
| 3 | Routing has the most how-to tickets despite published content | *Investigation:* have Support review the 7 how-to tickets against DOC-101/102/107 to see whether the answers already exist in content, and whether wording or discoverability needs work | Support + Maya (Routing docs owner, per data) |
| 4 | 4 open how-to tickets across the three features | Check with Support whether open tickets can be answered with existing or forthcoming content | Support lead |
| 5 | Process: the 7-day verification target was met for 1 of 3 features | Consider whether a verification step should be tied to each release date (process proposal, not a finding) | Product Education / Release management |

Owners are taken from the `owner` field in the documentation file or are role suggestions; they have not been confirmed.

## Data limitations and questions

- **Reporting month was assumed** (October 2026); see above.
- **Small samples:** 3 releases and 19 October tickets. Percentages move by 33.3 points per feature.
- **No ticket-to-release link exists in the data.** No ticket is attributed to a release.
- **Two Routing how-to tickets predate the release date.** T-010 (2026-10-02) and T-011 (2026-10-04) precede the 2026-10-05 release. Questions: was there a beta or early access, or is the release date or ticket date wrong?
- **Ticket volume ≠ comprehension or adoption.** Counts are tickets, not unique customers, and do not show whether customers read the content.
- **No usage data** (page views, search terms, asset views), so discoverability cannot be assessed.
- **`last_verified_at` is the only accuracy signal.** Modification dates are not treated as verification.
- **November data looks partial** (2 tickets only), so no November conclusions are drawn.
- **Coverage is by feature mapping and published status only**, not content quality or completeness.
- Input validation: 4 of 4 files present, 0 errors, 0 warnings.
- Questions for the team: Is DOC-104 awaiting review or blocked? Is EA-003/EA-004 planned? Should "verified within 7 days" apply to every published document or at least one?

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

*The JSON above is copied exactly from the calculation output (`monthly_metrics.json`).*

## Human review status

Pending review. The checklist in `references/review-checklist.md` has not been completed.
