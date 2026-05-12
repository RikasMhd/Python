a=5;
if(a==5):
    print("yes");
else:
    print("No");

print("===============")

marks=int(input("Marks :"))
attendance=int(input("Attendance :"))
if(marks>=55 and attendance>=80):
    print("Allowed Exam ")
else:
    print("Not Allowed Exam")

print("===============")

balance=int(input("Balance :"))
data=int(input("Data :"))
if balance>=100 or data>=20:
    print("Data working")
else:
    print("Data not Working")

print("===============")

orderAmount=1000
days="mon"
membership="gold"
if orderAmount>=900 and days in ["sat","mon","tue"] or membership=="gold":
    print("20% Discount")
else:
    print("No Discount")