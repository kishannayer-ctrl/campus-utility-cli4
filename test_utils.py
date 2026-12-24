import unittest
from sgpa import calculate_sgpa
from attendance import classes_needed

class TestCampusUtils(unittest.TestCase):
    def test_sgpa(self):
        self.assertEqual(calculate_sgpa([4, 4], [9, 8]), 8.5)

    def test_attendance(self):
        self.assertEqual(classes_needed(7, 10, 0.85), 10)

if __name__ == "__main__":
    unittest.main()
