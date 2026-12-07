# Data dictionary

All files are UTF-8 CSV files with a header row. Dates use ISO format `YYYY-MM-DD`. Empty values mean unknown or not supplied; they are not equivalent to zero or "no".

## releases.csv

| Field | Required | Meaning |
|---|---|---|
| release_id | yes | Unique release identifier |
| release_date | yes | Date the release shipped |
| release_name | yes | Human-readable release name |
| feature_id | yes | Primary feature affected |
| change_type | yes | `minor`, `behavior_change`, or `major` |
| change_summary | yes | Short description of the change |

One row represents one release-feature relationship. If one release affects multiple features, use multiple rows with the same `release_id`.

## documentation.csv

| Field | Required | Meaning |
|---|---|---|
| doc_id | yes | Unique document identifier |
| title | yes | Document title |
| feature_id | yes | Feature covered by the document |
| doc_type | yes | `article`, `guide`, `faq`, or `troubleshooting` |
| status | yes | `published`, `draft`, or `archived` |
| last_modified_at | no | Last content modification date |
| last_verified_at | no | Date a person explicitly checked content accuracy |
| owner | no | Fictional content owner |

## support_tickets.csv

| Field | Required | Meaning |
|---|---|---|
| ticket_id | yes | Unique ticket identifier |
| created_at | yes | Ticket creation date |
| feature_id | no | Related feature, if known |
| topic | yes | Normalised topic label |
| category | yes | `how_to`, `bug`, `billing`, or `other` |
| resolution_status | yes | `resolved`, `open`, or `escalated` |
| question_summary | yes | Synthetic, anonymised question summary |

Ticket records are not proof of root cause or learning failure.

## education_assets.csv

| Field | Required | Meaning |
|---|---|---|
| asset_id | yes | Unique asset identifier |
| title | yes | Asset title |
| feature_id | yes | Feature covered |
| asset_type | yes | `tutorial`, `video`, `interactive_demo`, or `onboarding_guide` |
| status | yes | `published`, `draft`, or `archived` |
| last_verified_at | no | Date a person explicitly checked the asset |
