"""class Laptop:
    chargerType="C-Type"

    def __init__(self):
        self.price=""
        self.brand=""

    def setPrice(self,prize):
        self.price=prize

    def getPrice(self):
        print(self.price)

    @classmethod
    def changeChargerType(cls):
        cls.chargerType="B-Type"
        print("Charger type changed C to B.")
        print(cls.chargerType)

    @staticmethod
    def info():
        print("This is Laptop class")
    
hp=Laptop()
hp.setPrice(58000)
hp.getPrice()
hp.changeChargerType()
hp.info()"""


class Student:

    count=0
    total_gpa=0

    def __init__(self,name,gpa):
        self.name=name
        self.gpa=gpa
        Student.count+=1
        Student.total_gpa+=gpa

    def get_info(self):
        return f"{self.name} : {self.gpa}"
    
    @classmethod
    def get_count(cls):
        return f"Total of Students : {cls.count}"
    
    @classmethod
    def get_avgGpa(cls):
        if cls.count==0:
            return 0
        else:               
            return f"Average gpa : {cls.total_gpa/cls.count:.2f}"

s1=Student("Alice",3.2)
s2=Student("Bob",3.1)
s3=Student("John",2.8)

print(Student.get_count())
print(Student.get_avgGpa())