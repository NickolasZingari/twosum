import unittest

from twosum import Solution


class TestTwoSum(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_basic_example(self):
        self.assertEqual(self.solution.twoSum([2, 7, 11, 15], 9), [0, 1])

    def test_non_adjacent_or_middle_elements(self):
        self.assertEqual(self.solution.twoSum([3, 2, 4], 6), [1, 2])

    def test_duplicate_values(self):
        self.assertEqual(self.solution.twoSum([3, 3], 6), [0, 1])

    def test_negative_numbers(self):
        self.assertEqual(self.solution.twoSum([-1, -2, -3, -4, -5], -8), [2, 4])

    def test_no_solution(self):
        self.assertEqual(self.solution.twoSum([1, 2, 3], 7), [])


if __name__ == "__main__":
    unittest.main()
