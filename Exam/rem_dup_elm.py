#rem_dup_elm
list1=[]
list2=[]
n=5
for i in range(n):
    get=int(input())
    list1.append(get)
print(f"Before {list1}")

for i in list1:
    if i not in list2:
        list2.append(i)

print(f"After {list2}")
