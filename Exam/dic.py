# student={"name":"Rikas","age":25,"gpa":3.5}
# for key in student:
    # print(key, student[key])

# print()

# for value in student.values():
    # print(value)

# print()

#Iterating over key-value pairs
# for key, value in student.items():
    # print(key, value)

# print(student.keys())   # Output: dict_keys(['name', 'age'])
# print(student.values()) # Output: dict_values(['Alice', 23])
# print(student.items())  # Output: dict_items([('name', 'Alice'), ('age', 23)])
# print(student.get("name"))       # Output: Alice
# print(student.get("major", "N/A")) # Output: N/A
# student.update({"major": "Physics", "GPA": 3.9})
# print(student)  # Output: {'name': 'Alice', 'age': 23, 'major': 'Physics', 'GPA': 3.9}

# Creating a dictionary of students
students = {
    "001": {"name": "Alice", "age": 22, "major": "Physics"},
    "002": {"name": "Bob", "age": 21, "major": "Chemistry"},
    "003": {"name": "Charlie", "age": 23, "major": "Mathematics"}
}

# Adding a new student
students["004"] = {"name": "David", "age": 20, "major": "Biology"}

# Updating a student's major
students["002"]["major"] = "Biochemistry"

# Removing a student
del students["003"]

# Printing all student records
for student_id, student_info in students.items():
    print(f"ID: {student_id}, Info: {student_info}")

