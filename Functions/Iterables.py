for number in reversed(range(1,6)):
    print(number)    #Try print(number,end=" "),print(number,end=" - ")

print()

dictionary={"A":1,"B":2,"C":3}

"""for key in dictionary.keys():
    print(key)"""

for key,value in dictionary.items():
    print(f"{key} : {value}")