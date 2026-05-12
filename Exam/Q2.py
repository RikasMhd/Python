number_table=[[8,3,0],[18,12],[25],[35,38],[43],[54,59],[62],[78],[83,80,87],[92,95]]
def table(number_table):
    a1,a2,a3,a4,a5,a6,a7,a8,a9,a10=number_table
    num=int(input("Enter Number: "))
    if num>=0 and num<10:
        a1.append(num)
        print(a1)
    elif num>=10 and num<20:
        a2.append(num)
        print(a2)
    elif num>=20 and num<30:
        a3.append(num)
        print(a3)
    elif num>=30 and num<40:
        a4.append(num)
        print(a4)
    elif num>=40 and num<50:
        a5.append(num)
        print(a5)
    elif num>=50 and num<60:
        a6.append(num)
        print(a6)
    elif num>=60 and num<70:
        a7.append(num)
        print(a7)
    elif num>=70 and num<80:
        a8.append(num)
        print(a8)
    elif num>=80 and num<90:
        a9.append(num)
        print(a9)
    elif num>=90 and num<100:
        a10.append(num)
        print(a10)
    else:
        print("Error!!.Enter Number Between 0-99.")

table(number_table)