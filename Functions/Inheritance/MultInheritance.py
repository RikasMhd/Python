class Animal:
    def __init__(self,name):
        self.name=name

    def eat(self):
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is sleeping")

class Rabbit(Animal):
    pass

class Prey(Animal):
    def flee(self):
        print(f"{self.name} is Fleeing")

class Predicator(Animal):
    def hunt(self):
        print(f"{self.name} is Hunting")

class Fish(Prey,Predicator):
    pass

rabbit=Rabbit("Rabbit")
prey=Prey("Prey")
predicator=Predicator("Predicator")
fish=Fish("Fish")

predicator.sleep()
fish.eat()