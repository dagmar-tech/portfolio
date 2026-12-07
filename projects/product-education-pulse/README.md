# Product Education Pulse

**An AI-assisted workflow for connecting SaaS product releases, customer-facing content, and support questions.**

Product Education Pulse helps a product team identify whether customer-facing documentation and educational materials are aligned with product changes, understand the questions customers are asking, and prioritise content improvements.

It supports two outputs:

- **Monthly Product Education Report** — a period-level overview of release coverage, documentation verification, education assets, and support-question patterns.
- **Release Impact Review** — a focused review of one release and the customer-facing materials that may need updating or verification.

The project uses **Acme Voice**, a fictional SaaS product, and entirely synthetic datasets.

## Project background

Product Education Pulse is an independent portfolio project inspired by a reporting automation skill I developed in a previous professional role.

That experience demonstrated the potential of combining AI-assisted workflows with Python-based data processing, structured reporting, and validation. I wanted to explore how similar principles could be applied to a different business context: connecting product releases, documentation, and customer support data to improve product education and identify potential knowledge gaps.

This project is independently designed and implemented using synthetic data. It does not reproduce any previous employer's internal processes, tools, data, or proprietary implementation.

## What it demonstrates

| Area | Demonstrated capabilities |
|---|---|
| Data processing | Python validation, data consolidation, and deterministic calculations |
| AI-assisted workflows | Claude Skills, structured instructions, evidence-based analysis |
| Documentation management | Content verification, product information consistency, release alignment |
| Customer experience | Analysis of recurring support questions and potential knowledge gaps |
| Quality assurance | Independent validation, traceability, and human review |
| Reporting | Turning structured operational data into actionable recommendations |

## Architecture

```text
Four CSV inputs
      |
      v
Input validation (Python)
      |
      v
Deterministic metric calculation (Python)
      |
      v
Verified metrics JSON
      |
      v
Claude interprets evidence and drafts report
      |
      v
Report validation (Python)
      |
      v
Human review and approval
```

Python performs data checks and calculations. Claude interprets the validated results and writes the narrative. Numerical claims must be represented in a machine-readable `verified_metrics` block so the report validator can compare them with the calculation output.

## Repository structure

```text
product-education-pulse/
├── SKILL.md
├── README.md
├── references/
│   ├── data-dictionary.md
│   ├── metrics-definitions.md
│   ├── monthly-report-template.md
│   ├── release-review-template.md
│   └── review-checklist.md
├── scripts/
│   ├── validate_inputs.py
│   ├── calculate_metrics.py
│   ├── validate_report.py
│   └── common.py
├── data/
│   ├── releases.csv
│   ├── documentation.csv
│   ├── support_tickets.csv
│   └── education_assets.csv
├── examples/
│   ├── monthly-report.md
│   └── release-impact-review.md
└── tests/
    └── test_workflow.py
```

## Quick start

Requirements: Python 3.9 or later. The scripts use only the Python standard library.

### 1. Validate the sample data

```bash
python scripts/validate_inputs.py --data-dir data
```

### 2. Calculate monthly metrics

```bash
python scripts/calculate_metrics.py monthly --data-dir data --month 2026-10 --output output/monthly_metrics.json
```

### 3. Calculate release metrics

```bash
python scripts/calculate_metrics.py release --data-dir data --release-id R-2026-103 --output output/release_metrics.json
```

### 4. Draft and validate a report

Use the relevant template in `references/`. Ask Claude to interpret the generated JSON and create a report. The report must include the exact `verified_metrics` JSON block from the calculation output.

```bash
python scripts/validate_report.py --report output/report.md --metrics output/monthly_metrics.json
```

### 5. Run tests

```bash
python -m unittest discover -s tests -v
```

## Install the Claude Skill

The installable skill package is distributed separately as `product-education-pulse-skill.zip`. It contains `SKILL.md`, the scripts, reference files, and synthetic sample data. Upload the ZIP through Claude's Skills interface where custom Skills are supported. The full repository ZIP is intended for portfolio review and development.

For the latest requirements and availability, consult Anthropic's [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) and [authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).

## Claude Skill testing results

The Claude Skill was tested using the four synthetic Acme Voice CSV datasets.
Both reporting workflows completed successfully:

| Test | Output | Result |
|---|---|---|
| Monthly reporting | [October 2026 Monthly Product Education Report](https://github.com/dagmar-tech/portfolio/blob/main/projects/product-education-pulse/examples/claude-generated/monthly-report.md) | Generated |
| Release assessment | [Call Recording Release Impact Review](https://github.com/dagmar-tech/portfolio/blob/main/projects/product-education-pulse/examples/claude-generated/release-impact-review.md) | Generated |

The corresponding machine-readable metrics are also included:

- [Monthly metrics JSON](https://github.com/dagmar-tech/portfolio/blob/main/projects/product-education-pulse/examples/claude-generated/monthly-metrics.json)
- [Release metrics JSON](https://github.com/dagmar-tech/portfolio/blob/main/projects/product-education-pulse/examples/claude-generated/release-metrics.json)

The embedded metrics JSON in each report was checked against its corresponding
standalone metrics file. Both matched exactly.

**Validation scope:** this comparison verifies the embedded numerical metrics.
It does not independently verify every natural-language statement or
recommendation. Both reports remain drafts and require human review before use.

These are actual outputs from testing the Claude Skill, rather than the
illustrative reports in the `examples/` directory.

See [Claude-generated test outputs](https://github.com/dagmar-tech/portfolio/blob/main/projects/product-education-pulse/examples/claude-generated/README.md)
for additional context.

## Metric interpretation and limitations

- Documentation verification is measured using the explicit `last_verified_at` date, not the last modified date.
- A document counts as verified within seven calendar days only when its verification date falls from the release date through six days after it (inclusive), i.e. within a seven-day window.
- Support-ticket counts indicate questions recorded in the sample data. They do not prove that customers failed to learn, that documentation caused the question, or that a release caused the ticket.
- Month-over-month comparisons require records for both the selected month and the preceding calendar month.
- Missing or unknown values are not silently converted to zero.
- This demo does not measure product usage, feature adoption, customer comprehension, or learning outcomes.

## Sample scenarios

The synthetic data deliberately includes:
- A release feature with no published documentation.
- A published article verified outside the seven-day post-release window.
- A feature with documentation but no dedicated educational asset.
- A recurring how-to topic whose volume changes month over month.
- A support topic that needs human interpretation rather than an automatic conclusion.

## Human review

The workflow creates drafts only. A human reviewer must check the source data, metric definitions, interpretation, recommendations, and intended audience before sharing a report. See `references/review-checklist.md`.

## License and data

All product names, releases, tickets, documents, assets, and example outputs are fictional and created for this portfolio demonstration. No real customer or employer data is included.
