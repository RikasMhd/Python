fruits=["Apple","Orange","Mango","PineApple"]
meats=["Chiken","Goat","Fish"]
numbers=[5,9,8,3,1]

collections=[fruits,meats,numbers]
print(collections) #[['Apple', 'Orange', 'Mango', 'PineApple'], ['Chiken', 'Goat', 'Fish'], [5, 9, 8, 3, 1]]
print(collections[0][2])  #Mango
print(collections[2][3]) #3

print("====================================")

collections=[["Apple","Orange","Mango","PineApple"],
            ["Chiken","Goat","Fish"],
            [5,9,8,3,1]]

for c in collections:
    print(c)

print()

for c in collections:
    for d in c:
        print(d)

print()

for c in collections:
    for d in c:
        print(d,end=" ")

print()

for c in collections:
    for d in c:
        print(d,end=" ")
    print()


print("====================================")

num_pad=((1,2,3),
         (4,5,6),
         (7,8,9),
         ("*",0,"#"))

for row in num_pad:
    for num in row:
        print(num,end=" ")
    print()


