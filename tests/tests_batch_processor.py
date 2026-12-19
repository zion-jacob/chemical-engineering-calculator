import unittest
from src.batch_processor import (
    calculate_average_yield, find_low_yield_batches,
    find_batches_above_temperature, find_highest_yield_batch,
    summarise_batches,
)

SAMPLE = [
    {"batch_id": "B001", "temperature": 75, "agitation_rpm": 120, "yield": 86},
    {"batch_id": "B002", "temperature": 78, "agitation_rpm": 130, "yield": 91},
    {"batch_id": "B003", "temperature": 82, "agitation_rpm": 150, "yield": 94},
    {"batch_id": "B004", "temperature": 68, "agitation_rpm": 110, "yield": 79},
    {"batch_id": "B005", "temperature": 80, "agitation_rpm": 140, "yield": 92},
    {"batch_id": "B006", "temperature": 72, "agitation_rpm": 115, "yield": 83},
]

class TestBatchProcessor(unittest.TestCase):
    def test_average(self):
        self.assertAlmostEqual(calculate_average_yield(SAMPLE), 87.5)

    def test_low_yield(self):
        self.assertEqual(
            [b["batch_id"] for b in find_low_yield_batches(SAMPLE, 85)],
            ["B004", "B006"],
        )

    def test_temperature_filter(self):
        self.assertEqual(
            [b["batch_id"] for b in find_batches_above_temperature(SAMPLE, 78)],
            ["B003", "B005"],
        )

    def test_highest_batch(self):
        self.assertEqual(find_highest_yield_batch(SAMPLE)["batch_id"], "B003")

    def test_summary_count(self):
        self.assertEqual(summarise_batches(SAMPLE)["batch_count"], 6)

    def test_empty_data_rejected(self):
        with self.assertRaises(ValueError):
            calculate_average_yield([])

if __name__ == "__main__":
    unittest.main()
