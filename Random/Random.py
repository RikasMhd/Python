import random

min=1
max=100
options=("Rock","Paper","Scissor")
cards=["2","5","1","0","9","3"]

num1=random.randint(min,max)
num2=random.random()
option=random.choice(options)
card=random.shuffle(cards)

print(num1) 
print(num2)
print(option)
print(cards)