list1=[5,9,6,3,3,9,5]
list2=[0,8,6,9,7,5,4,3]

def merge(list1,list2):
    merged=list1+list2
    list=[]
    for i in merged:
        if i not in list:
            list.append(i)
    return list
print(merge(list1,list2))


