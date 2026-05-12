from car import Car

car1=Car("Audi",2024,"Red")
car2=Car("Benz",2020,"Blue")

print(car1.model)
print(car2.year)
car1.drive()
car2.stop()

car1.describe()
car2.describe()