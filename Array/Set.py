a={1,2,3,4}

a.add(10)
print("Add 10 :",a)

a.remove(2)
print("Remove 2 :",a)

a.pop() #Remove 1st index
print("Pop :",a)

a.clear()
print("Clear :",a)
print("=====================")


num1={1,2,3,4}
num2={4,5,6,7}
print(num1 | num2)
print(num1 & num2)
print(num1 - num2)