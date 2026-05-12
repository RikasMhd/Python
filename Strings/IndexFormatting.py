price1=3000.14159
price2=-98856.12
price3=1240.597

print("Approximate Values")
print(f"Price 1 is ${price1:.1f}")
print(f"Price 3 is ${price3:.2f}")

print("")
print("For Space ")
print(f"Price 1 is ${price1:15}") #It have 15 Spaces
print(f"Price 2 is ${price2:040}") #if We give less than 9 spaces that prints same value
print(f"Price 3 is ${price3:8}")

print("")
print("Add ,")
print(f"Price 1 is ${price1:,.2f}")
print(f"Price 2 is ${price2:,.2f}")
print(f"Price 3 is ${price3:+,.2f}")