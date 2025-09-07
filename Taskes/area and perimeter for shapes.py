from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def calculateArea(self):
        pass
    
    @abstractmethod
    def calculatePerimeter(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def calculateArea(self):
        return math.pi * self.radius ** 2
    
    def calculatePerimeter(self):
        return 2 * math.pi * self.radius

class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def calculateArea(self):
        s = (self.a + self.b + self.c) / 2
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5
    
    def calculatePerimeter(self):
        return self.a + self.b + self.c

circle = Circle(4)
triangle = Triangle(6, 7, 8)

print("Circle area:", circle.calculateArea())
print("Circle perimeter:", circle.calculatePerimeter())
print("Triangle area:", triangle.calculateArea())
print("Triangle perimeter:", triangle.calculatePerimeter())