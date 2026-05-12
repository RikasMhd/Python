from abc import ABC, abstractmethod

class Shape:
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return 3.14*self.radius**2
    
class Square(Shape):
    def __init__(self,side):
        self.side=side

    def area(self):
        return self.side**2
    

class Triangular(Shape):
    def __init__(self,base,height):
        self.base=base
        self.height=height

    def area(self):
        return (self.base*self.height)/2
    
class Pizza(Circle):
    def __init__(self, tooping,radius):
        super().__init__(radius)
        self.tooping=tooping
    
Shape=[Circle(4),Square(9),Triangular(7,6),Pizza("pepporoni",15)]

for shape in Shape:
    print(f"{shape.area()} cm^2")

       