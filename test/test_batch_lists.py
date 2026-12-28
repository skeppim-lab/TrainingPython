import unittest

from exercise.functions.removeDuplicated import removeDuplicated
from exercise.functions.verifyPresence import VerifyPresence


class TestListBatch(unittest.TestCase):
    def test_verify_presence_finds_existing_item(self):
        self.assertTrue(VerifyPresence(["a", "b", "c"], "b"))

    def test_verify_presence_returns_false_for_missing_item(self):
        self.assertFalse(VerifyPresence([1, 2, 3], 4))

    def test_verify_presence_returns_false_for_empty_list(self):
        self.assertFalse(VerifyPresence([], "item"))

    def test_remove_duplicated_returns_sorted_unique_values(self):
        self.assertEqual(removeDuplicated([3, 1, 3, 2, 1, 3]), [1, 2, 3])

    def test_remove_duplicated_keeps_input_unchanged(self):
        values = [3, 1, 3]

        result = removeDuplicated(values)

        self.assertEqual(values, [3, 1, 3])
        self.assertIsNot(result, values)

    def test_remove_duplicated_handles_empty_and_unique_lists(self):
        self.assertEqual(removeDuplicated([]), [])
        self.assertEqual(removeDuplicated([4, 2, 1]), [1, 2, 4])


if __name__ == "__main__":
    unittest.main()
