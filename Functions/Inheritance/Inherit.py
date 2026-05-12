class Dad():
    def phone(self):
        print("Dad's Phone")

class Son(Dad):
    def money(self):
            print("Money From Dad") 

class Mother(Son):
    def laptop(self):
        print("Mom's laptop")

class grandFather(Mother):
     def thatha(self):
          print("Kaasu thaada mahane")


print("Calling from son")
d1=Son()
d1.phone()
d1.money()

print("")
print("Calling from mother")
d2=Mother()
d2.laptop()
d2.phone()
d2.money()

print("")
print("Calling from grand father")
d3=grandFather()
d3.thatha()
d3.phone()
d3.laptop()
d3.money()