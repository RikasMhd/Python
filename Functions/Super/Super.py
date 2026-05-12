"""
class a():
    def __init__(self):
        print("A")
    
    def display(self):
        print("You are in class A")

class b():
    def __init__(self):
        print("B")
    
    def display(self):
        print("You are in class B")

c1=b()
#prints B 
"""

"""
class a():
    def __init__(self):
        print("A")
    
    def display(self):
        print("You are in class A")

class b(a):
    
    def display(self):
        print("You are in class B")

c1=b()
#prints A
"""

"""
class a():
    def __init__(self):
        print("A")
    
    def display(self):
        print("You are in class A")

class b(a):
    def __init__(self):
        print("B")
    
    def display(self):
        print("You are in class B")

c1=b()
#prints A then B
A
B
"""

"""
class a():
    def __init__(self):
        print("A")
    
    def display(self):
        print("You are in class A")

class b(a):
    def __init__(self):
        super().display()  #try super(). __init__()
        print("B")
    
    def display(self):
        print("You are in class B")

c1=b()
"""
"""
class a():
    def __init__(self):
        print("A")
    
    def display(self):
        print("You are in class A")

class b():
    def __init__(self):
        super(). __init__()  #try super().display() 
        print("B")
    
    def display(self):
        print("You are in class B")

class c(a,b):
    def __init__(self):
        super(). __init__()
        print("C")
    
    def display(self):
        print("You are in class C")

c1=c()

#output will be print a first 
so output is ,
A
C
"""
class a():
    def __init__(self):
        print("A")
    
    def display(self):
        print("You are in class A")

class b():
    def __init__(self):
        super(). __init__()  #try super().display() 
        print("B")
    
    def display(self):
        print("You are in class B")

class c(b,a):
    def __init__(self):
        super(). __init__()
        print("C")
    
    def display(self):
        print("You are in class C")

c1=c()#Here output will be print b first.then b calls a .so final output is A,B,C