class dad():
    def money(self):
        print("dad money")

class land():
    def important(self):
        print("important land")

class son1(dad,land):
    pass

class son2(dad):
    pass

class son3(land):
    pass

print("Son 1")
s1=son1()
s1.money()
s1.important()

print("")
print("Son 2")
s2=son2()
s2.money()
