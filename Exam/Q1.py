a=[]
get=int(input())
while get!=0:
    swap=0
    a.append(get)
    get=int(input())

n=len(a)
for i in range(n-1):
    for j in range(n-i-1): 
        if a[j]>a[j+1]:
            swap=a[j]
            a[j]=a[j+1]
            a[j+1]=swap

print(a)
