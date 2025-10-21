from abc import ABC, abstractmethod

#Абстрактный базовый класс для геометрических фигур
class Shape(ABC):

    n_dots = None

    def __init__(self):
        pass


    @abstractmethod
    def area(self) -> float:
        #Вычисление площади фигуры
        pass
    

    @abstractmethod
    def validate(self):
        pass
       