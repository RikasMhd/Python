fruits=["Apple","Banana","Orange","Grapes","Cocunut"]

"""
print(fruits)   #print ['Apple', 'Banana', 'Orange', 'Grapes']=All items
print(fruits[0:2]) #print between index 0 to 1 (not 2)
print(fruits[:2]) #print first 2 values
print(fruits[2:]) #print after two values
print(fruits[0:3]) #print between index  0 and 2
print(fruits[::2]) #print every second values
print(fruits[::3])

print("")
print(fruits[0:-2]) #print backward before 2 values
print(fruits[:-2]) #print backward before 2 values
print(fruits[-2:]) #print backward two values
print(fruits[::-2]) #print backward every second values
print(fruits[-2::]) #print forward every second values

"""

print("Length :",len(fruits))
print("PineApple" in fruits) #Check PineApple in fruits

fruits[1]="pineApple"
print("Added PineApple for index 1 :",fruits)

fruits.append("Guava")
print("Append Guava :",fruits)

fruits.remove("pineApple")
print("Remove PineApple :",fruits)

fruits.insert(3,"WoodApple")
print("insert WoodApple in 3rd index :",fruits)

fruits.sort()
print("Sort :" ,fruits)

fruits.reverse()
print("Reverse : ",fruits)

print("Check index of Apple :",fruits.index("Apple"))

print("Count of Apple :",fruits.count("Apple"))

fruits.clear()
print("After Clear :",fruits)
