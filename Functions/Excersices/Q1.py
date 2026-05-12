class Shape():
    def area(self):
        return 0

class Rectangle(Shape):
    def area(self,l,w):
        return l*w

c1=Rectangle()
print("Area is ",c1.area(12,2))