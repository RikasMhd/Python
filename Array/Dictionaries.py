capitals={"USA":"Washington",
          "SriLanka":"Colombo",
          "India":"NewDelhi"}

print(capitals.get("Japan")) 

if capitals.get("India"):
    print("That Capital Exists")
else:
    print("That Capital Doesn't Exists")

capitals.update({"Germany":"Berlin"})
print(capitals)  #{'USA': 'Washington', 'SriLanka': 'Colombo', 'India': 'NewDelhi', 'Germany': 'Berlin'}

"""
capitals.pop("India")
print(capitals)  #{'USA': 'Washington', 'SriLanka': 'Colombo', 'Germany': 'Berlin'}

capitals.popitem() #Last Element Remove
print(capitals)  #{'USA': 'Washington', 'SriLanka': 'Colombo'}

capitals.clear() # {}
print(capitals)
"""

keys=capitals.keys()
for key in keys:
    print(key)

print("")

values=capitals.values()
for value in values:
    print(value)