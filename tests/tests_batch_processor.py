import unittest
import pandas as pd

from src.batch_processor import (
    calculate_average_yield,
    find_low_yield_batches,
    find_batches_above_temperature,
    find_highest_yield_batch,
    summarise_batches,
)


def sample_data():
    return pd.DataFrame([
        {"Batch_ID": "B001", "Temperature_C": 75, "Batch_Yield_pct": 86},
        {"Batch_ID": "B002", "Temperature_C": 78, "Batch_Yield_pct": 91},
        {"Batch_ID": "B003", "Temperature_C": 88, "Batch_Yield_pct": 94},
        {"Batch_ID": "B004", "Temperature_C": 68, "Batch_Yield_pct": 79},
    ])


class TestBatchProcessor(unittest.TestCase):
    def test_average_yield(self):
        self.assertAlmostEqual(calculate_average_yield(sample_data()), 87.5)

    def test_low_yield_filter(self):
        result = find_low_yield_batches(sample_data(), 80)
        self.assertEqual(result["Batch_ID"].tolist(), ["B004"])

    def test_temperature_filter(self):
        result = find_batches_above_temperature(sample_data(), 80)
        self.assertEqual(result["Batch_ID"].tolist(), ["B003"])

    def test_highest_yield(self):
        result = find_highest_yield_batch(sample_data())
        self.assertEqual(result["Batch_ID"], "B003")

    def test_summary_count(self):
        result = summarise_batches(sample_data())
        self.assertEqual(result["batch_count"], 4)

    def test_empty_data_rejected(self):
        with self.assertRaises(ValueError):
            calculate_average_yield(pd.DataFrame())


if __name__ == "__main__":
    unittest.main()
