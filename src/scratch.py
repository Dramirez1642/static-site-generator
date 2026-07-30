class Shape:
    def __init__(self, kind, size):
        self.kind = kind
        self.size = size

from enum import Enum

class ShapeType(Enum):
    CIRCLE = "circle"
    SQUARE = "square"

areas = {
    ShapeType.CIRCLE: lambda x: 3.14*((x/2)**2),
    ShapeType.SQUARE: lambda x: x**2
}

def get_area(shape):
    return areas[shape.kind](shape.size)

my_square = Shape(ShapeType.SQUARE, 2)
my_circle = Shape(ShapeType.CIRCLE, 2)

print(get_area(my_circle))
print(get_area(my_square))