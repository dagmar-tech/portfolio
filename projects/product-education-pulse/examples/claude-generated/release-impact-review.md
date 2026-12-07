# Release Impact Review — R-2026-103 Call Recording Controls (Acme Voice)

> **DRAFT — HUMAN REVIEW REQUIRED**
> Fictional/synthetic data. Not for distribution until a reviewer approves.

## Release overview

| Field | Value |
|---|---|
| Release ID | R-2026-103 |
| Release name | Call Recording Controls |
| Release date | 2026-10-23 |
| Change type | minor |
| Change summary | Added a retention setting to recording preferences. |
| Feature affected | F-RECORDING (the only feature mapped to this release) |

## Customer-facing content impact

| Feature | Published documentation | Verified within 7 days | Published education assets | Follow-up |
|---|---|---|---|---|
| F-RECORDING | None (0) | No (window: 2026-10-23 through 2026-10-29) | None (0) | Yes — see recommended actions |

**Verified findings (from the calculated metrics and source records):**
- No published documentation exists for F-RECORDING in the supplied inventory, so there is nothing eligible for the 7-day verification check. The result is "not verified" for that reason.
- No published education asset exists for F-RECORDING.
- Only published records count as customer-facing content, so the draft items below are not counted as coverage.

**Draft content on file (not counted, from the source records):**

| Record | Type | Status | Last modified | Last verified |
|---|---|---|---|---|
| DOC-104 "Configure recording retention" (owner: Nina) | guide | draft | 2026-10-24 | Not recorded |
| EA-004 "Recording retention quick guide" | onboarding_guide | draft | n/a (field not in file) | Not recorded |

A missing verification date is treated as unknown, not as verified. The modification date on DOC-104 is not evidence of accuracy.

**Not known from this data:** whether DOC-104 or EA-004 are close to publishable, who is reviewing them, or the date the inventory was exported (see unknowns).

## Related customer questions

**Window:** how-to tickets tagged F-RECORDING created 2026-10-23 through 2026-11-05 (release date through release date + 13 days).

**Verified count:** 6 how-to tickets fall in the window (all with topic "Recording retention settings").

| Ticket | Created | Status | Question summary |
|---|---|---|---|
| T-021 | 2026-10-24 | open | Where can I change recording retention? |
| T-022 | 2026-10-26 | resolved | How long are recordings stored? |
| T-023 | 2026-10-28 | resolved | Can I set different retention periods? |
| T-024 | 2026-10-30 | open | Who can change recording retention? |
| T-025 | 2026-11-02 | resolved | Does retention apply to archived calls? |
| T-026 | 2026-11-04 | resolved | Can we export recordings before deletion? |

Of the 6 tickets, 2 are open (T-021, T-024) and 4 are resolved. These status counts come from the ticket records directly, not from the validated metrics block.

**Not counted:** T-029 (2026-10-25, F-RECORDING, category `other`, open) concerns account permissions. It is not a how-to ticket, so it is excluded from the 14-day how-to count.

**Observations:**
- All six questions concern the retention setting or closely related retention behaviour.
- The questions span locating the setting, how it works, who can change it, and what happens to archived calls or exports before deletion.

**Hypotheses (not verified):**
- H1: Customers may lack a published reference for the new retention setting. This fits the absence of published content, but the tickets do not say whether customers looked for documentation.
- H2: The later questions (archived calls, export before deletion, permissions) may point to scenarios the draft content does not yet cover. The draft contents were not supplied, so this cannot be checked.
- H3: The questions may simply reflect natural interest in a new setting that any content would not have prevented.

**No causal claim is made.** The data associates these tickets with the feature and a time window. It does not link any ticket to the release, and it has no baseline of F-RECORDING tickets before the release, so a rise cannot be assessed.

## Recommended actions

| Priority | Evidence | Action | Suggested owner |
|---|---|---|---|
| 1 | F-RECORDING has 0 published docs and 0 published assets; DOC-104 is a draft with no verification date | Confirm the status of DOC-104: review, verify and publish it, or document why it is on hold | Nina (DOC-104 owner, per data); Product Education |
| 2 | 2 open how-to tickets (T-021, T-024) on retention settings | Ask Support whether these can be answered now and whether answers can be reused as content input | Support lead |
| 3 | Later tickets ask about archived calls, export before deletion and who can change retention | *Investigation:* ask Product to confirm the intended behaviour for these cases so the guide addresses them accurately | Product manager (role suggestion) |
| 4 | EA-004 is a draft with no verification date | Decide whether the quick guide is needed at launch or can follow the documentation | Product Marketing / Product Education |
| 5 | No document was verified within 7 days of release | *Process proposal:* tie a verification checkpoint to the release date for features like this one | Product Education / Release management |

Owners come from the `owner` field or are role suggestions; they have not been confirmed.

## Unknowns and dependencies

- **Export date is unknown.** The files carry no snapshot date. Content status (published or draft) reflects the file at export and may have changed since. The latest ticket in the data is 2026-11-04.
- **Window may be incomplete.** The 14-day window ends 2026-11-05, but the last ticket on file is dated 2026-11-04. The 6-ticket count could be understated if the ticket export stops before the window closes.
- **No baseline.** There are no F-RECORDING how-to tickets before the release in this data, so the 6 tickets cannot be compared with an earlier level.
- **No ticket-to-release link.** The mapping is by feature and date only.
- **Ticket counts are not customer counts**, and ticket volume does not show comprehension, adoption or learning outcomes.
- **Small sample.** 6 tickets cannot support trend or significance claims.
- **Draft content not reviewed.** The text of DOC-104 and EA-004 was not available, so adequacy is unknown.
- **No usage data** (page views, search terms, asset views), so discoverability cannot be assessed.
- **Verification field only.** `last_verified_at` is the only accuracy signal, and it is empty for both drafts.
- **Questions for the team:** Is DOC-104 blocked or awaiting review? Was the retention setting available to all customers on 2026-10-23, or rolled out gradually? Are there customer-facing release notes outside this data?

## Verified metrics

```json
{
  "mode": "release",
  "release_id": "R-2026-103",
  "release_name": "Call Recording Controls",
  "release_date": "2026-10-23",
  "change_types": [
    "minor"
  ],
  "change_summaries": [
    "Added a retention setting to recording preferences."
  ],
  "features": [
    {
      "feature_id": "F-RECORDING",
      "published_documentation": [],
      "published_documentation_count": 0,
      "verified_document_ids_within_7_days": [],
      "verified_within_7_days": false,
      "published_education_assets": [],
      "published_education_asset_count": 0,
      "how_to_tickets_in_14_day_window": 6,
      "ticket_window": "2026-10-23 through 2026-11-05"
    }
  ],
  "limitations": [
    "Ticket counts are associated with features and a time window; they do not prove the release caused the questions.",
    "Only published content is counted as customer-facing coverage.",
    "A missing verification date is treated as unknown, not verified."
  ]
}
```

*The JSON above is copied exactly from the calculation output (`release_metrics.json`).*

## Human review status

Pending review. The checklist in `references/review-checklist.md` has not been completed.
