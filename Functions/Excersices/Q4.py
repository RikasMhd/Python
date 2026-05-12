class Employee():
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

class Manager(Employee):
    def __init__(self,name,salary,department):
        super().__init__(name,salary)
        self.department=department

    def display(self):
        print("Name: ",self.name,"\nSalary: ",self.salary,"\nDepartment: ",self.department)

c1=Manager("Rikas","1 000 000","Computer Science")
c1.display()