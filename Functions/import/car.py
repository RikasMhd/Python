class Car:
    def __init__(self,model,year,color):
        self.model=model
        self.year=year
        self.color=color
    def drive(self):
        print(f"You Drive {self.model}")
    def stop(self):
        print(f"You Stop {self.model}")

    def describe(self):
        print(f"Name : {self.model} , Year : {self.year} , Color : {self.color}")


        