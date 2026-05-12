import math

x=3.14
y=-4
z=5

result1=round(x)
result2=abs(y)
result3=pow(4,3)
result4=max(x,y,z)
result5=min(x,y,z)

print(f"Round :{result1}")
print(f"Absolute Value(Abs) :{result2}")
print(f"POW :{result3}")
print(f"Max :{result4}")
print(f"Min :{result5}")


a=float(input("Enter a :"))
b=float(input("Enter b :"))
power=pow(a,b)
sqrt=math.sqrt(pow(a,2)+pow(b,2))
print(f"Power of a and b {power:.2f}")
print(f"Power of sqrt(a*a+b*b) is {sqrt:.2f}")