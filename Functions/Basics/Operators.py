word="APPLE"
letter=input("Enter Letter :")

if letter in word: 
    print(f"There is Letter {letter}")
else:
    print(f"{letter} Not Found")

print()

#    OR
"""if letter not in word: 
    print(f"{letter} Not Found")
else: 
    print(f"There is Letter {letter}")"""



grades={"Rikas":"A","Mhd":"B","Alice":"C"}
student=input("Enter Name of Student :")

if student in grades: 
    print(f"{student} in Grade {grades[student]}")
else:
    print(f"{student} Not Found")

print()

gmail="rikas_mhd20@gmail.com"
if "@" in gmail and "gmail" in gmail:
    print("Its Valid")
else:
    print("Its not Valid")
