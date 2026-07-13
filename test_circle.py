import unittest
from math import pi
from circle import area


class TestCircleArea(unittest.TestCase):

    def test_area(self):
        self.assertAlmostEqual(area(1), pi)
        self.assertAlmostEqual(area(0), 0)
        self.assertAlmostEqual(area(2.1), pi * 2.1 ** 2)


if __name__ == "__main__":
    unittest.main()
"""
Test Results:

The unit test ran successfully and all test cases passed. The tests verified
that the area() function correctly calculated the area of a circle using
different radius values, including a radius of 0 and a decimal value. Seeing
"OK" in the results means the function behaved as expected and no errors or
failed assertions were found during testing.
"""