#doubles=[expression for value in variable if condition]
doubles=[x*2 for x in range(1,11)]
triples=[y*3 for y in range(1,11)]
squares=[z*z for z in range(1,11)]

fruits=["Apples","Oranges","Grapes"]
f1=[fruits.upper() for fruits in fruits]

numbers=[1,8,-9,5,0,6,-9,-4,-3.2,-7]
positive=[num for num in numbers if num>=0]
negative=[num for num in numbers if num<0]
odd=[num for num in numbers if num%2!=0]
even=[num for num in numbers if num%2==0]

print("Doubles :",doubles)
print("Triples :",triples)
print("Squares :",squares)
print("Fruits :",f1)
print("Positive :",positive)
print("Negative :",negative)
print("Odd :",odd)
print("Even :",even)