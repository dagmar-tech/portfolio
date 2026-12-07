import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tests"))

from common import load_all
from validate_inputs import validate
from calculate_metrics import monthly, release_review
from validate_report import validate as validate_report

DATA = ROOT / "data"

class WorkflowTests(unittest.TestCase):
    def test_input_validation_passes(self):
        errors, warnings, tables = validate(DATA)
        self.assertEqual(errors, [])
        self.assertEqual(len(tables), 4)

    def test_monthly_metrics_expected_values(self):
        metrics = monthly(DATA, "2026-10")
        self.assertEqual(metrics["releases_shipped"], 3)
        self.assertEqual(metrics["released_feature_count"], 3)
        self.assertEqual(metrics["published_documentation"]["features_covered"], 2)
        self.assertEqual(metrics["documentation_verification_within_7_days"]["features_verified"], 1)
        self.assertEqual(metrics["published_education_assets"]["features_covered"], 1)
        self.assertEqual(metrics["support_questions"]["how_to_tickets_current_month"], 16)

    def test_release_review_expected_record(self):
        metrics = release_review(DATA, "R-2026-103")
        feature = metrics["features"][0]
        self.assertEqual(feature["feature_id"], "F-RECORDING")
        self.assertEqual(feature["published_documentation_count"], 0)
        self.assertEqual(feature["published_education_asset_count"], 0)

    def test_sample_reports_validate(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            monthly_file = tmp / "monthly.json"
            release_file = tmp / "release.json"
            monthly_file.write_text(json.dumps(monthly(DATA, "2026-10")), encoding="utf-8")
            release_file.write_text(json.dumps(release_review(DATA, "R-2026-103")), encoding="utf-8")
            self.assertEqual(validate_report(ROOT / "examples/monthly-report.md", monthly_file), [])
            self.assertEqual(validate_report(ROOT / "examples/release-impact-review.md", release_file), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
