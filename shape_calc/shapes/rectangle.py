import math
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from shape_calc.shapes.base import Shape

#Пример реализации добавления новой фигуры
class Rectangle(Shape):

    n_dots = 4


    def __init__(self, a: float, b: float):
        self.a = a
        self.b = b
   
    
    def __repr__(self) -> str:
        return f"Rectangle(a = {self.a}, b = {self.b})"


    def area(self) -> float:
        s = self.a * self.b
        return s
    

    def perimeter(self) -> float:
        perimeter = 2 * (self.a + self.b)
        return perimeter


    def is_right_angled(self) -> bool:
        return True
    

    def validate(self):
        if self.a <= 0 or self.b <= 0:
            raise ValueError("Все стороны прямоугольника должны быть положительными числами")
        return True

        
