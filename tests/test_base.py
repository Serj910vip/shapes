import unittest
import math
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from shape_calc.shapes.base import Shape


class TestBaseShape(unittest.TestCase):

    #тест, что Shape - абстрактный класс
    def test_shape_is_abstract(self):
        with self.assertRaises(TypeError):
            Shape()


if __name__ == "__main__":
    unittest.main()
