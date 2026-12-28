import unittest

from exercise.functions.maximum import maximum
from exercise.functions.sumList import sumList


class TestNumericBatch(unittest.TestCase):
    def test_maximum_returns_greatest_value(self):
        self.assertEqual(maximum([4, 9, 2, 9, 1]), 9)

    def test_maximum_handles_all_negative_values(self):
        self.assertEqual(maximum([-8, -3, -12]), -3)

    def test_sum_list_returns_zero_for_empty_list(self):
        self.assertEqual(sumList([]), 0)

    def test_sum_list_adds_integer_and_float_values(self):
        self.assertEqual(sumList([2, 3, 4]), 9)
        self.assertEqual(sumList([1.5, 2, 0.5]), 4.0)


if __name__ == "__main__":
    unittest.main()
