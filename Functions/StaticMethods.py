class Employee:
    def __init__(self,name,position):
        self.name=name
        self.position=position

    def getInfo(self):
        return f"{self.name} : {self.position}"
    
    @staticmethod
    def is_valid_position(position):
        valid_positions=["Manager","Cahsier","Cook","Janitor"]
        return position in valid_positions
    
emp1=Employee("Alice","Manager")
emp2=Employee("Bob","Cashier")
emp3=Employee("John","Cook")

print(emp1.getInfo())
print(emp2.getInfo())
print(emp3.getInfo())

print(Employee.is_valid_position("Scientist"))
print(Employee.is_valid_position("Cook"))
