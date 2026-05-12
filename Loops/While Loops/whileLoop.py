print("Ex1: ")
correct_pin="1234"
enter_pin=""
while correct_pin!=enter_pin:
    enter_pin=input("Enter Your pin: ")
print("Access Granted")

print("")
print("Ex2: ")
name=input("Enter Your Name :")
while name=="":
    print("You did not Enter You Name.")
    name=input("Enter Your Name :")

print(f"Hello {name}")

print("")
print("Ex3: ")
food=input("Enter Your Fav Food :")
while food=="q":
    print(f"You Like {food}")
    food=input("Enter another Food You Like :")
print("bye")

"""
principle=float(input("Enter Principle Amount :"))
rate=float(input("Enter Rate Amount :"))
time=float(input("Enter Time Amount :"))

while principle<0 :
    principle=float(input("Enter Principle Amount :"))
    if principle<0 :
        print("principle can't be less then zero")

while rate<0 :
    rate=float(input("Enter Rate Amount :"))
    if rate<0:
        print("Rate can't be less then zero")

while time<0:
    time=float(input("Enter Time Amount :"))
    if time<0 :
        print("Time can't be less then zero")

total=principle*pow((1+rate/100),time)
print(f"Balance After {time} year /s: ${total:.2f}") 
"""
principle=0
rate=0
time=0

while True :
    principle=float(input("Enter Principle Amount :"))
    if principle<0 :
        print("principle can't be less then zero")
    else:
        break

while True :
    rate=float(input("Enter Rate Amount :"))
    if rate<0:
        print("Rate can't be less then zero")
    else:
        break

while True:
    time=float(input("Enter Time Amount :"))
    if time<0 :
        print("Time can't be less then zero")
    else:
        break

total=principle*pow((1+rate/100),time)
print(f"Balance After {time} year /s: ${total:.2f}")