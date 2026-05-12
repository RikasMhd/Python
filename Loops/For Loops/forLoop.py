n=10
for i in range(n):
    if i>5:
        break
    print(i)

print("============")
a=[5,1,-8,-32,0,7,35,20,-8,-0.54,0.27]
for num in a:
    if num<0:
        continue
    print(num)

print("============")
b=[0,1,5,5,4,8,6,3,2,1,0,0,7,6,45,5]
for j in b:
    if j==2:
        break
    print(j)