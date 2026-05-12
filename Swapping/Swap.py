a = 10
b = 20

print("Before swapping:")
print("a =", a)
print("b =", b)

#Method 1
temp = a
a = b
b = temp

#Method 2
a = a + b  # a becomes sum of original a and b
b = a - b  # b becomes original a
a = a - b  # a becomes original b

#Method 3
a, b = b, a  # This is the built-in method


print("After swapping:")
print("a =", a)
print("b =", b)