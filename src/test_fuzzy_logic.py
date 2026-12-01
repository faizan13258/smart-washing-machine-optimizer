
"""Automated tests for the fuzzy washing-machine controller."""

import unittest

from src.fuzzy_logic import predict_fuzzy


class TestFuzzyLogic(unittest.TestCase):

    def test_normal_prediction(self):
        result = predict_fuzzy({
            "dirt_level": 70,
            "load_kg": 5,
            "fabric_type": "Cotton",
            "water_availability": "Medium",
        })

        self.assertEqual(
            list(result["predictions"].keys()),
            [
                "wash_time_min",
                "water_consumption_l",
                "detergent_ml",
                "spin_speed_rpm",
            ],
        )

        for value in result["predictions"].values():
            self.assertTrue(value > 0)

    def test_boundary_inputs(self):
        cases = [
            (0, 0.1, "Delicate", "Low"),
            (100, 10, "Wool", "High"),
        ]

        for dirt, load, fabric, water in cases:
            with self.subTest(fabric=fabric):
                result = predict_fuzzy({
                    "dirt_level": dirt,
                    "load_kg": load,
                    "fabric_type": fabric,
                    "water_availability": water,
                })
                self.assertTrue(result["predictions"])

    def test_fabric_spin_limits(self):
        limits = {
            "Cotton": 1200,
            "Synthetic": 900,
            "Delicate": 700,
            "Wool": 600,
        }

        for fabric, limit in limits.items():
            with self.subTest(fabric=fabric):
                result = predict_fuzzy({
                    "dirt_level": 70,
                    "load_kg": 5,
                    "fabric_type": fabric,
                    "water_availability": "Medium",
                })

                self.assertLessEqual(
                    result["predictions"]["spin_speed_rpm"],
                    limit,
                )

    def test_invalid_inputs(self):
        invalid_cases = [
            {"dirt_level": 101, "load_kg": 5,
             "fabric_type": "Cotton", "water_availability": "Medium"},

            {"dirt_level": -1, "load_kg": 5,
             "fabric_type": "Cotton", "water_availability": "Medium"},

            {"dirt_level": 50, "load_kg": 11,
             "fabric_type": "Cotton", "water_availability": "Medium"},

            {"dirt_level": 50, "load_kg": 5,
             "fabric_type": "Unknown", "water_availability": "Medium"},

            {"dirt_level": 50, "load_kg": 5,
             "fabric_type": "Cotton", "water_availability": "Unknown"},
        ]

        for case in invalid_cases:
            with self.subTest(case=case):
                with self.assertRaises(ValueError):
                    predict_fuzzy(case)

    def test_missing_input(self):
        with self.assertRaises(ValueError):
            predict_fuzzy({
                "dirt_level": 50,
                "load_kg": 5,
            })


if __name__ == "__main__":
    unittest.main(verbosity=2)
