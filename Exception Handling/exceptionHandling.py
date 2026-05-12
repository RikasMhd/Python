"""
1.try
2.except
3.finally
"""
try:
    number =int(input("Enter Number :"))
    print(1/number)

except ZeroDivisionError:
    print("You cant divide by zero ")

except ValueError:
    print("Enter only numbers Please")

except Exception:
    print("Something went Wrong")

finally:
    print("Do Some cleanup here")