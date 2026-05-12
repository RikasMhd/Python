"""class Fruit:
    def __init__(self,col):
        self.color=col
c1=Fruit("Red")
print(c1.color)
"""

class Teacher:
    def __init__(self,name,reg):
        self.name=name
        self.regNo=reg
    def display(self):
        print("Name : ",self.name)
        print("Reg.No : ",self.regNo)
t1=Teacher("Rikas","2023/csc/046")
t2=Teacher("Mayiz","2038/csc/009")
t1.display()
t2.display()