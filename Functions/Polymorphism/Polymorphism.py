"""
class Animal():
    def sound(self):
        print("Animal makes Sound")

class Dog(Animal):
    pass
    
c1=Dog()
output is Animal makes Sound.
"""

class Animal():
    def sound(self):
        print("Animal makes Sound")

class Dog(Animal):
    def sound(self):
        print("Dog Barks")

class Bird(Animal):
    def sound(self):
        print("Bird Sing")

c1=Dog()
c1.sound()

c2=Bird()
c2.sound()