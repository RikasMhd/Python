shop={"Pizza":3.00,
      "Natchos":4.50,
      "Popcorn":6.00,
      "Fries":2.50,
      "Chips":1.00,
      "Soda":3.00}

cart=[]
total=0

for key,value in shop.items():
    print(f"{key:10} : {value:.2f}")  #10 is space

while True:
    food=input("Select Food (q to quit) :")
    if food=="q":
        break
    elif shop.get(food) is not None:
        cart.append(food)

#print(cart)

for price in cart:
    total+=shop.get(price)
    print(price,end="\n")

print()
print(f"Total is ${total}")
