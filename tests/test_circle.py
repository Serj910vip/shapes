import unittest
import math
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from shape_calc.shapes.circle import Circle


class TestCircle(unittest.TestCase):

    #тест создания круга
    def test_circle_create(self):
        circle = Circle(5)
        self.assertEqual(circle.radius, 5)

    #тест с невалидным радиусом
    def test_circle_invalid_radius(self):
        circle1 = Circle(-1)
        circle2 = Circle(0)

        with self.assertRaises(ValueError):
            circle1.validate()
        
        with self.assertRaises(ValueError) as context:
            circle2.validate()

    #тест вычисления площади
    def test_circle_area(self):
        circle = Circle(5)
        self.assertAlmostEqual(circle.area(), math.pi * 5 ** 2, places = 5)
   
    #тест валидации
    def test_circle_validation(self):
        valid_circle = Circle(5)
        self.assertTrue(valid_circle.validate())

        invalid_circle = Circle(5)
        invalid_circle.radius = -5

        with self.assertRaises(ValueError) as context:
            invalid_circle.validate()

        self.assertEqual(str(context.exception), "Ошибка, радиус не может быть отрицательным числом")

    #тест метода для чисел с плавающей точкой
    def test_circle(self):
        circle = Circle(5)
        self.assertAlmostEqual(circle.area(), math.pi * 5 ** 2, places = 5)
        

if __name__ == "__main__":
    unittest.main()
