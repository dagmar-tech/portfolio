# Metrics definitions and business rules

## Monthly mode

The selected month is a calendar month (`YYYY-MM`). The comparison month is the immediately preceding calendar month.

### Releases shipped
Count distinct `release_id` values with `release_date` in the selected month.

### Released features
Count distinct `feature_id` values associated with releases in the selected month.

### Published documentation coverage
Numerator: distinct released features with at least one documentation record whose status is `published`.

Denominator: distinct released features in the selected month.

### Verification within seven calendar days
For each released feature, find the earliest relevant release date in the selected month. The feature is counted as verified within seven days when at least one published document for that feature has a non-empty `last_verified_at` date from the release date through six calendar days after it, inclusive.

This is a simple portfolio-demo rule. It avoids counting a document verified long before the release as post-release verification. If a feature has multiple releases in the same month, the earliest release is used for this monthly metric; the release-specific mode should be used for precise per-release assessment.

### Published education-asset coverage
Numerator: distinct released features with at least one education asset whose status is `published`.

Denominator: distinct released features.

### How-to tickets
Count tickets with `category=how_to` and `created_at` in the selected month. Compare with the immediately preceding month when data exists for both months.

### Top support topics
Rank topic labels by ticket count in the selected month. Ties are sorted alphabetically. The counts describe recorded tickets, not unique customers.

## Release mode

For one release ID:
- List all features associated with the release.
- For each feature, list published documentation and published education assets.
- Calculate whether at least one published document was verified between the release date and six calendar days after it, inclusive.
- Count how-to tickets associated with the feature in the 14 calendar days beginning on the release date (release date through release date + 13 days).
- Do not infer that those tickets were caused by the release.

## General rules

- Percentages are rounded to one decimal place.
- If a denominator is zero, return `null`, not zero.
- Missing dates are unknown and do not count as verified.
- Only `published` records count as available customer-facing content.
- A published document without a verification date is not verified.
- Support ticket totals are ticket counts, not customer counts.
