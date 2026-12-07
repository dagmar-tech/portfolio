# Interview demo guide

## 5–7 minute walkthrough

1. **Frame the problem (30 seconds):** SaaS releases move quickly; customer-facing guides and tutorials can lag behind, while Support sees recurring questions.
2. **Show the skill structure (45 seconds):** point out `SKILL.md`, reference files, Python scripts, and synthetic datasets. Explain the two reporting modes.
3. **Run input validation (30 seconds):** `python scripts/validate_inputs.py --data-dir data`.
4. **Generate monthly metrics (45 seconds):** `python scripts/calculate_metrics.py monthly --data-dir data --month 2026-10 --output /tmp/monthly.json`.
5. **Show the monthly report (90 seconds):** highlight content coverage, verification timing, how-to question patterns, and the limitations.
6. **Show release mode (60 seconds):** calculate `R-2026-103` and open `examples/release-impact-review.md`.
7. **Explain safeguards (45 seconds):** Python owns the numbers; Claude owns evidence-based synthesis; the report validator checks the embedded metrics block; a person reviews and approves before sharing.

## Useful interview talking points

- Why calculations are deterministic: an LLM should not be the source of truth for metrics.
- Why `last_verified_at` is separate from `last_modified_at`: editing content is not the same as checking accuracy.
- Why ticket volume is not treated as proof of poor education: support data is a signal that needs context.
- Why the report is a draft: recommendations and content accuracy need human review.
- Why there are two modes: the monthly view supports prioritisation; the release view supports timely execution.

## Live prompts to try in Claude

- "Create the October 2026 monthly Product Education Report using the supplied data."
- "Review release R-2026-103. What customer-facing materials need attention?"
- "Which findings are facts, which are interpretations, and what cannot be concluded from this dataset?"
