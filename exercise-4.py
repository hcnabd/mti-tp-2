import math

class Shape:
    def area(self):
        raise NotImplementedError("subclasses must implement area()")

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

shapes = [
    Rectangle(4, 5),
    Circle(3),
    Triangle(6, 2)
]

for s in shapes:
    print(f"{type(s).__name__} area =", s.area())

def print_area(obj):
    try:
        print("area =", obj.area())
    except AttributeError:
        print("this object is not shape-like")

class FakeShape:
    def area(self):
        return 42

print_area(Rectangle(2, 3))
print_area(FakeShape())   
print_area("not a shape")  