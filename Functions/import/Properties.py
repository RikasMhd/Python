class Rectangle:
    def __init__(self,width,height):
        self._height=height
        self._width=width

    @property
    def width(self):
        return f"Width is {self._width}"
    
    @property
    def height(self):
        return f"Height is {self._height}"
    
    @width.setter
    def width(self,new_width):
        if new_width>0:
            self._width=new_width
        else:
            print("Width must greater than 0")

    @height.setter
    def height(self,new_height):
        if new_height>0:
            self._height=new_height
        else:
            print("Height must greater than 0")

    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted")

    @height.deleter
    def height(self):
        del self._height
        print("Height has been deleted")
    

r1=Rectangle(5,7)
r1.width=10
r1.height=-6

print(r1.width)
print(r1.height)

del r1.width
del r1.height