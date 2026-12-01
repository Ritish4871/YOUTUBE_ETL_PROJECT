"""Small unit tests for MediaPulse validation and transformation."""
import unittest
import pandas as pd

from src.transform import transform_data
from src.validate import validate_data


class MediaPulsePipelineTests(unittest.TestCase):
    def setUp(self):
        self.raw = pd.DataFrame([
            {
                "snapshot_date": "2026-11-28",
                "video_id": "vid-001",
                "title": "  Sample Video  ",
                "channel": "Example Channel",
                "category": "News",
                "country": "in",
                "views": "1000",
                "likes": "50",
                "comments": "5",
            },
            {
                "snapshot_date": "not-a-date",
                "video_id": "vid-002",
                "title": "Bad Date",
                "channel": "Example Channel",
                "category": "News",
                "country": "IN",
                "views": "200",
                "likes": "10",
                "comments": "1",
            },
        ])

    def test_transform_standardizes_text_and_numbers(self):
        transformed = transform_data(self.raw)
        self.assertEqual(transformed.loc[0, "title"], "Sample Video")
        self.assertEqual(transformed.loc[0, "country"], "IN")
        self.assertEqual(transformed.loc[0, "views"], 1000)

    def test_validation_rejects_invalid_required_date(self):
        transformed = transform_data(self.raw)
        valid, rejected = validate_data(transformed)
        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 1)
        self.assertIn("snapshot_date", rejected.loc[0, "reject_reason"])

    def test_missing_optional_engagement_counts_become_zero(self):
        raw = self.raw.iloc[[0]].copy()
        raw.loc[raw.index[0], "likes"] = None
        transformed = transform_data(raw)
        valid, rejected = validate_data(transformed)
        self.assertEqual(len(rejected), 0)
        self.assertEqual(int(valid.loc[0, "likes"]), 0)


if __name__ == "__main__":
    unittest.main()
