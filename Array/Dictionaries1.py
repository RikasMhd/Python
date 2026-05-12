student={"Name":"Rikas","Age":22,"Sex":"Male"}
print(student)
print(student["Name"])
print("==========")

for key,value in student.items():
    print(key,value)
print("================")
student["Subject"]="Math"
student["Age"]=25
print(student)
print("==========")

del student["Sex"]
student.pop("Subject")
print(student)