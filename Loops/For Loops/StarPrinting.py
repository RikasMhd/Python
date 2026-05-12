"""
*****
*****
*****
*****
*****
"""
n=5
for i in range(n):
        for j in range(n):
            print("*",end=" ")
        print("")

print(" ")
"""
printing:
*
* *
* * *
* * * *
* * * * *
"""
for p in range(n):
        for q in range(p+1):
            print("*",end=" ")
        print("")

print(" ")

"""
printing
* * * * *
* * * *
* * *
* *
*
"""
for k in range(n):
        for l in range(n-k):#for l in range(k,n)
            print("*",end=" ")
        print("")


for a in range(n):
        for b in range(a,n):
            print(" ",end=" ")
        for b in range(a+1):
            print("*",end=" ")
        print("")

print(" ")