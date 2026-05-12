# even=lambda x,y :x+y
# print(even(5,2))

# numbers=[3,8,1,6]
# great=list(filter(lambda x:x>5,numbers))
# print(great)

from functools import reduce
# mult=reduce(lambda x,y:x*y,numbers)
# print(mult)

# result=[]
# x=[1,2,3,5]
# for i in x:
    # if i%2==1:
        # result.append(i**2)

# print(result)
# sum=reduce (lambda x,y:x*y,result)  
# print(sum)

sum=reduce(lambda x,y:x+y,map(lambda x:x**2,filter(lambda x:x%2==1,[1, 2, 3, 4])))
print(sum)

longest=reduce(lambda a,b:a if len(a)>len(b) else b,["banana","apple"])
print(longest)

flatten=reduce(lambda x, y: x + y, [[1, 2], [3, 4]]) # [1, 2,3, 4]
print(flatten)

vowels=len(list(filter(lambda c: c in "aeiou", "hello"))) # 2# 5.
print(vowels)