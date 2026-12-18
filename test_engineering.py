import unittest

from src.engineering import (
    calculate_batch_volume,
    calculate_occupancy,
    calculate_heating_time_minutes,
)


class TestEngineeringCalculations(unittest.TestCase):
    def test_batch_volume(self):
        self.assertAlmostEqual(calculate_batch_volume(200, 1.0), 200)

    def test_occupancy(self):
        self.assertAlmostEqual(calculate_occupancy(600, 1000), 60)

    def test_heating_time(self):
        # Q = 100 * 2 * 10 = 2000 kJ; at 10 kW, ideal time = 200 s.
        self.assertAlmostEqual(
            calculate_heating_time_minutes(100, 2, 10, 10),
            200 / 60,
        )

    def test_zero_density_rejected(self):
        with self.assertRaises(ValueError):
            calculate_batch_volume(100, 0)

    def test_invalid_efficiency_rejected(self):
        with self.assertRaises(ValueError):
            calculate_heating_time_minutes(100, 2, 10, 10, 1.2)


if __name__ == "__main__":
    unittest.main()
