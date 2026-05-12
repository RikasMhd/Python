class Shape:
    def __init__(self,color,is_filled):
        self.color=color
        self.is_filled=is_filled

    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")

class Circle(Shape):
    def __init__(self,color,is_filled,radius):
        super().__init__(color,is_filled)
        self.radius=radius

    def describe(self):
        print(f"It is Circle with an area of {3.14*self.radius*self.radius}")
        super().describe()


class Square(Shape):
    def __init__(self,color,is_filled,width):
        super().__init__(color,is_filled)
        self.width=width

    def describe(self):
        print(f"It is Square with an area of {self.width*self.width}")
        super().describe()

class Tringular(Shape):
    def __init__(self,color,is_filled,width,height):
        super().__init__(color,is_filled)
        self.height=height
        self.width=width

    def describe(self):
        print(f"It is Tringular with an area of {(self.width*self.height)/2}")
        super().describe()

circle=Circle("Red",True,8)
square=Square("Blue",False,9)
tringular=Tringular("Grey",True,3.69,4)
circle.describe()
square.describe()
tringular.describe()