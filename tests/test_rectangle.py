import unittest
import math
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from shape_calc.shapes.rectangle import Rectangle

class TestRectangle(unittest.TestCase):

    #тест создания прямоугольника
    def test_rectangle_create(self):
        rectangle = Rectangle(5, 10)
        self.assertEqual(rectangle.a, 5)
        self.assertEqual(rectangle.b, 10)

    ##тест на отрицательные стороны прямоугольника
    def test_rectangle_negative_side(self):
        neg_rectangle1 = Rectangle(-5, 10)
        with self.assertRaises(ValueError):
            neg_rectangle1.validate()

        neg_rectangle2 = Rectangle(5, -10)
        with self.assertRaises(ValueError):
            neg_rectangle2.validate()

        neg_rectangle3 = Rectangle(-5, -10)
        with self.assertRaises(ValueError):
            neg_rectangle3.validate()

    #тест вычисления площади
    def test_rectangle_area(self):
        rectangle = Rectangle(5, 10)
        self.assertAlmostEqual(rectangle.area(), 50)

        rectangle = Rectangle(4.5, 5.5)
        self.assertAlmostEqual(rectangle.area(), 24.75, places=5)

    def test_rectangle_perimeter(self):
        rectangle = Rectangle(4, 5)
        self.assertEqual(rectangle.perimeter(), 18)

    #тест определения прямоугольности
    def test_right__angled_rectangle(self):
        right_rectangle1 = Rectangle(5, 10)
        self.assertTrue(right_rectangle1.is_right_angled())

        right_rectangle2 = Rectangle(4.5, 5.5)
        self.assertTrue(right_rectangle2.is_right_angled())

    #тест валидации прямоугольника
    def test_rectangle_validation(self):
        #валидный прямоугольник
        valid_rectangle = Rectangle(5, 10)
        self.assertTrue(valid_rectangle.validate())

        #невалидный прямоугольник
        invalid_rectangle = Rectangle(5, 10)
        invalid_rectangle.b = 0
        with self.assertRaises(ValueError):
            invalid_rectangle.validate()


if __name__ == "__main__":
    unittest.main()
        
