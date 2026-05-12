class Vehicle():
    def Start(self):
        print("Vehicle Started")

class Car(Vehicle):
    def Start(self):
        print("Car Started")

c1=Car()
c1.Start()