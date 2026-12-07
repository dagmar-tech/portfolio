---
name: product-education-pulse
description: Analyzes synthetic or user-provided SaaS release, documentation, education-asset, and support-ticket data to create a monthly product education report or a release impact review. Use when asked to assess release documentation coverage, content verification, customer how-to questions, product education gaps, or release communication priorities.
---

# Product Education Pulse

## Purpose

Help a SaaS product team keep customer-facing product information aligned with product changes and identify potential customer knowledge gaps.

The skill supports two modes:

1. **Monthly report** — a period-level view of release coverage, documentation verification, education assets, and customer questions.
2. **Release impact review** — a focused assessment of one release and the customer-facing content that may need attention.

Use Python for data validation and all calculations. Use Claude for interpretation, evidence-based narrative, and recommendations. Never estimate or invent metrics.

## Important boundaries

- This project is an independent portfolio demonstration. The included Acme Voice product, records, scenarios, and outputs are fictional and synthetic.
- Do not imply that support-ticket volume proves customer understanding, product adoption, or learning outcomes.
- Do not claim that documentation is accurate merely because it was modified. Use the explicit `last_verified_at` field.
- Do not infer that a ticket was caused by a release unless the data explicitly links it.
- Treat missing values as unknown, not as zero.
- Do not send, publish, or distribute a report. Produce a draft for human review.
- Do not include personal or confidential customer information in reports. If user-provided files contain it, flag this and ask for an anonymized export before processing.

## Inputs

The expected CSV files are:

- `releases.csv`
- `documentation.csv`
- `support_tickets.csv`
- `education_assets.csv`

See [references/data-dictionary.md](references/data-dictionary.md) for schemas and business rules.

## Workflow

### 1. Identify the mode and reporting scope

If the user has not specified a mode, ask whether they want a monthly report or a release impact review.

For monthly mode, ask for a reporting month in `YYYY-MM` format if it cannot be determined from the request or supplied configuration. Do not silently use the current date.

For release mode, ask for a `release_id` if it is not clear.

### 2. Locate and validate inputs

Confirm that all four CSV files are available. If a required file is missing, explain which analysis cannot be completed; do not fabricate replacement records.

Run:

```bash
python scripts/validate_inputs.py --data-dir data
```

If validation fails, summarize the errors and stop before calculating metrics. Warnings must be carried into the report as limitations.

### 3. Calculate verified metrics

Monthly report:

```bash
python scripts/calculate_metrics.py monthly --data-dir data --month YYYY-MM --output output/monthly_metrics.json
```

Release impact review:

```bash
python scripts/calculate_metrics.py release --data-dir data --release-id RELEASE_ID --output output/release_metrics.json
```

Use the JSON output as the single source of truth for numerical claims. Do not recalculate values mentally or with prose reasoning. Put exact numerical results in the Verified metrics block and avoid restating figures in free-form narrative; this keeps the validator's scope clear.

### 4. Interpret the evidence

Read [references/metrics-definitions.md](references/metrics-definitions.md) and the generated metrics JSON.

For every finding:
- State the observed evidence.
- Explain why it may matter.
- Distinguish evidence from interpretation.
- Avoid causal language unless the source data supports causality.
- Identify missing context or low sample sizes.

For support topics, use the ticket records and aggregated topic counts. Do not claim that a topic is a knowledge gap solely because it is frequent; consider whether the documentation exists and whether tickets are unresolved.

### 5. Draft the report

Use the relevant template:
- [references/monthly-report-template.md](references/monthly-report-template.md)
- [references/release-review-template.md](references/release-review-template.md)

Include a machine-readable `verified_metrics` JSON block in the report. Copy it exactly from the metrics JSON output. This block is required for automated report validation.

Recommendations must be specific, actionable, and traceable to a finding. Where evidence is insufficient, phrase recommendations as investigations rather than conclusions.

### 6. Validate the report

Run:

```bash
python scripts/validate_report.py --report output/report.md --metrics output/monthly_metrics.json
```

For release mode, use `release_metrics.json`.

If validation fails, correct the report and rerun validation. Do not present an invalid report as validated.

### 7. Human review

Complete [references/review-checklist.md](references/review-checklist.md). Mark the report **DRAFT — HUMAN REVIEW REQUIRED** until a reviewer approves the findings, recommendations, and intended audience.

## Output quality rules

- Use clear, concise business language.
- Include the reporting period or release identifier.
- Show counts alongside percentages where applicable.
- Explain denominators and time windows.
- Show month-over-month direction only when both periods have valid data.
- Separate verified metrics, qualitative observations, recommendations, and limitations.
- Do not overstate the significance of small changes or small samples.
- Keep the report useful to Product, Support, and Product Marketing stakeholders.

## Example requests

- "Create the October 2026 Product Education Report from the four CSV files."
- "Review release R-2026-103 and identify which customer-facing materials need attention."
- "Show me which newly released features have no published guide or tutorial."
- "Prepare a draft report and flag anything that needs human verification."
