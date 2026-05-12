class Calculation:
    def __init__(self,a,b):
        self.var1=a
        self.var2=b
    def add(self):
        return self.var1+self.var2
    def mult(self):
        return self.var1*self.var2
    def div(self):
        return self.var1/self.var2
    def sub(self):
        return self.var1-self.var2
    
add=Calculation(5,8)
print("Addition : ",add.add())
print("Subtraction : ",add.sub())
print("Multiplication : ",add.mult())
print("Division : ",add.div())

