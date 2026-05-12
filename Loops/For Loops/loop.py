"""
print("print Apple")
for i in "apple":
    print(i)

print("print number 1 to 9")
for i in range(10):
    print(i)

print("print number range")
for i in range(1,11):
    print(i)
"""
'''print("Multiplication Table")
n=int(input("Enter Number:"))
for j in range(1,n+1):
        print(j," * "," 2 = ",j*2)

a=int(input("Enter Number1:"))
b=int(input("Enter Number2:"))
for k in range(a+1,b):
        print(k)
'''
print("Count Odd Numbers")
count=0
sum=0
for l in range(1,11):
    if(l%2!=0):
        count=count+1   
        sum=sum+l; 
print("Count ",count)
print("Sum ",sum)