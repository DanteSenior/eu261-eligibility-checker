import copy
import unittest

from eligibility import RULES, check, distance_km, load_json

class EligibilityTests(unittest.TestCase):

    def test_distance_london_to_ny(self):\
        self.assertAlmostEqual(distance_km("LHR","JFK"), 5540, delta=50)

    def test_eligible_short_haul(self):
        eligible, amount, _ = check("CDG", "FCO", False, 4, "Technical fault")
        self.assertTrue(eligible)
        self.assertEqual(amount, 250)

    def test_exactly_three_hours_is_eligible(self):
        self.assertTrue(check("CDG", "FCO", True, 3, "Technical fault")[0])

    def test_under_three_hours_not_eligible(self):
        self.assertFalse(check("CDG", "FCO", True, 2.9, "Technical fault")[0])

    def test_extraordinary_circumstance_not_eligible(self):
        self.assertFalse(check("CDG", "FCO", True, 5, "Severe weather")[0])

class ErrorHandlingTest(unittest.TestCase):
    def same_airport_test(self):
        with self.assertRaise(ValueError):
            check("LHR", "LHR", True, 4, "Technical fault")

    def test_unknown_cause(self):
        with self.assertRaises(ValueError):
            check("CDG", "FCO", True, 4, "Bored pilot")
    
    def test_missing_data_file(self):
        with self.assertRaises(RuntimeError):
            load_json("missing.json")
if __name__ == "__main__":
    unittest.main()
    