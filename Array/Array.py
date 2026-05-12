"""
1. array: []
2.tupple:()
3.set: {}
"""

a=[1,2,3,4]
a.append(5)
print(a)
print()

a.append(True)
print(a)
print()

a.append("Array")
print(a)
print()

a.insert(2,250)#here 2 is th position .now in output 250 insert in 2nd position 
print(a)
print()

a.pop(5)#5th index element is removed
print(a)
print()

b=[10,11,12,13]
a.extend(b)#merged a,b
print(a)
print()

#Tupple :once we create tupple .then we can't chance anything in that
c=(1,2,4,5,8)

print(c.count(1))
print()

print(len(c))
print()
#c.append(150),c[2]#these are not worked.if we changed anything in tupple we changed into list

d=list(c)
print(d)
print()

d.append(25)
print(d)