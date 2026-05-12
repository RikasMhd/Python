class Animal:
    def __init__(self,name):
        self.name=name
        self.isAlive=True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

class Dog(Animal):
    def __init__(self,name):
        self.name=name
        self.isAlive=True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

class Cat(Animal):
    def __init__(self,name):
        self.name=name
        self.isAlive=True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

class Mouse(Animal):
    def __init__(self,name):
        self.name=name
        self.isAlive=True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

dog=Dog("Puppy")
cat=Cat("Scooby")
mouse=Mouse("Micky")

dog.eat()
cat.sleep()
cat.sleep()
mouse.sleep()