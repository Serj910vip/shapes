import unittest
import math
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from shape_calc.shapes.triangle import Triangle

class TestTriangle(unittest.TestCase):
        
    #тест создания треугольника
    def test_triangle_create(self):
        triangle = Triangle(3, 4, 5)
        self.assertEqual(triangle.a, 3)
        self.assertEqual(triangle.b, 4)
        self.assertEqual(triangle.c, 5)


    #тест с невалидными сторонами
    def test_invalid_sides_triangle(self):
        #не выполняется неравенство треугольника
        triangle1 = Triangle(1, 1, 3)
        with self.assertRaises(ValueError):
            triangle1.validate()

        #одна из сторон равна 0
        triangle2 = Triangle(2, 0, 3)
        with self.assertRaises(ValueError):
            triangle2.validate()
          
        #одна из сторон отрицательная
        triangle3 = Triangle(2, -1, 3) 
        with self.assertRaises(ValueError):
            triangle3.validate()


    #тест вычисления площади
    def test_triangle_area(self):
        triangle = Triangle(3, 4, 5)
        self.assertAlmostEqual(triangle.area(), 6.0)


    #тест определения прямоугольногоо треугольника
    def test_right_triangle_rectangle(self):
        right_triangle = Triangle(3, 4, 5)
        self.assertTrue(right_triangle.is_right_angled())

        not_right_triangle = Triangle(3, 4, 6)
        self.assertFalse(not_right_triangle.is_right_angled())


    #тест валидации треуагольника
    def test_triangle_validation(self):
        #валидные треугольники
        valid_triangle1 = Triangle(3, 4, 5)
        self.assertTrue(valid_triangle1.validate())
        valid_triangle2 = Triangle(5, 5, 5)
        self.assertTrue(valid_triangle2.validate())

        #невалидные треугольники
        invalid_triangle = Triangle(3, 4, 5)
        invalid_triangle.c = 10
        with self.assertRaises(ValueError) as context:
            invalid_triangle.validate()



if __name__ == "__main__":
    unittest.main()
