import copy
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass


class Square(Shape):
    def __init__(self , size):
        self.size = size

    def draw(self):
        print(f"Drawing a square of size {self.size}")

class Circle(Shape):
    def __init__(self , radius):
        self.radius = radius

    def draw(self):
        print(f"Drawing a Circle of radius {self.radius}")

class AbstractArt():
    def __init__(self , bg_color , shapes):
        self.bg_color = bg_color
        self.shapes = shapes

    def draw(self):
        print(f"Background Color is {self.bg_color}")
        [x.draw() for x in self.shapes]

if __name__ == '__main__':
    shapes = [Square(5) , Square(3) ,Circle(8)]
    art1 = AbstractArt("red" , shapes)

    art2 = copy.copy(art1) # just reference 
    art3 = copy.deepcopy(art1) # just reference 
    print("Art 1........")
    art1.draw()
    print(id(art1))
    print("Art 2........")
    art2.draw()
    print(id(art2))
    print("Art 3........")
    art3.draw()
    print(id(art3))


# output : 
# Art 1........
# Background Color is red
# Drawing a square of size 5
# Drawing a square of size 3
# Drawing a Circle of radius 8
# 4419214640
# Art 2........
# Background Color is red
# Drawing a square of size 5
# Drawing a square of size 3
# Drawing a Circle of radius 8
# 4419097680
# Art 3........
# Background Color is red
# Drawing a square of size 5
# Drawing a square of size 3
# Drawing a Circle of radius 8
# 4419098320