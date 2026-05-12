add =lambda x,y:x+y
print(add(3,5))

num=[1,2,3,4,5]
squares=map(lambda x:x**2,num)#applies Conditions
print(list(squares))

even=filter(lambda x:x%2==0,num)#Filter Results
print(list(even))


from functools import reduce

product=reduce(lambda x,y:x*y,num)
print(product) 