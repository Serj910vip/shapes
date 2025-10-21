import unittest
import math
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from shape_calc.shapes.circle import Circle
from shape_calc.shapes.triangle import Triangle
from shape_calc.shapes.rectangle import Rectangle 
from shape_calc.calc.area_calc import calc_area


class TestArea(unittest.TestCase):

    def test_calc_area(self):
        shapes = [Circle(5), Triangle(3, 4, 5), Rectangle(3, 4)]
        areas = [calc_area(shape) for shape in shapes]
        self.assertAlmostEqual(areas[0], math.pi * 25, places = 2)
        self.assertAlmostEqual(areas[1], 6.0, places = 2)
        self.assertAlmostEqual(areas[2], 12.0, places = 2)


if __name__ == "__main__":
    unittest.main()
