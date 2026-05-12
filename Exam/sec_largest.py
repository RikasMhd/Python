list1=[12,7,45,12,10,8,0,16]
largest=max(list1)
print(largest)

second=[sec for sec in list1 if largest>sec]
print(second)
print(max(second))