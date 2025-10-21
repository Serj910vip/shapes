import math
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from shape_calc.shapes.base import Shape

class Triangle(Shape):

    n_dots = 3 #количество точек 


    def __init__(self, a: float, b: float, c: float):
        self.a = a
        self.b = b
        self.c = c
 


    def __repr__(self) -> str:
        return f"Triangle(a = {self.a}, b = {self.b}, c = {self.c})"


    def area(self) -> float:
        #формула Герона
        p = (self.a + self.b + self.c) / 2
        s = (p * (p - self.a) * (p - self.b) * (p - self.c)) ** 0.5
        return s
    

    def is_right_angled(self) -> bool:
        #Теорема Пифагора
        sides = [self.a, self.b, self.c]
        sides.sort()
        c = math.isclose(sides[0] ** 2 + sides[1] ** 2, sides[2] ** 2, rel_tol=1e-9)    
        return c
    

    def validate(self):
        sides = [self.a, self.b, self.c]
        if any(side <= 0 for side in sides):
            raise ValueError("Все стороны в треугольнике должны быть положительными числами")
        #проверка на неравенство: каждая сторона меньше суммы двух других
        if not (self.a + self.b > self.c and 
                self.a + self.c > self.b and 
                self.b + self.c > self.a): 
            raise ValueError("Неравенство треугольника не выполнено")
        return (self.a, self.b, self.c)
