import math
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from shape_calc.shapes.base import Shape

#Функция вычисления площади фигуры без знания её типа в compile-time
def calc_area(shape: Shape) -> float:
    return shape.area()