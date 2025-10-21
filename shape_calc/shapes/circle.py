import math
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from shape_calc.shapes.base import Shape

class Circle(Shape):

    def __init__(self, radius: float):
        self.radius = radius

    

    def __repr__(self) -> str:
        return f"Circle(radius = {self.radius})"

    
    def area(self) -> float:
        s = math.pi * self.radius ** 2
        return s
    

    def validate(self):
        if self.radius <= 0:
            raise ValueError("Ошибка, радиус не может быть отрицательным числом")
        return True