arr=[]
n=int(input("Enter Number: "))
for i in range(n):
    num=int(input())
    arr.append(num)
print(f"Before Sorting {arr}")

swap=0
for i in range(len(arr)-1):
    for j in range(len(arr)-i-1):
        if arr[j]>arr[j+1]:
            swap=arr[j]
            arr[j]=arr[j+1]
            arr[j+1]=swap

print(f"after sorting {arr}")