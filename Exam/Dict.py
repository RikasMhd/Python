# Initial student grades dictionary
student_grades = {"Alice": "A", "Bob": "B", "John": "A", "Mary": "C"}
print("Initial student grades:")
print(student_grades)

# Function to add a student
def add_student(student_grades, name, grade):
    student_grades[name] = grade
# Adding more students
add_student(student_grades, "Diana", "A")
add_student(student_grades, "Ethan", "B")
add_student(student_grades, "Fiona", "A")
add_student(student_grades, "George", "C")
add_student(student_grades, "Hannah", "B")

# Print the final dictionary
print("\nFinal student grades:")
for student, grade in student_grades.items():
    print(f"{student}: {grade}")

print(student_grades)


def remove_student(student_grades,name):
    if name in student_grades:
        del student_grades[name]
    else:
        print(f"{name} not found" )
remove_student(student_grades,"Alice")
print(student_grades)


def get_grade(student_grades,name):
    if name in student_grades:
        return student_grades[name]
    else:
        return f"{name} not found in Dictionary"

print(get_grade(student_grades,"Bob"))




def average_grades(student_grades):
    grade_scale={"A":4,"B":3,"C":2,"D":1}
    if not student_grades:
        return "No students in the dictionary."
    
    total = 0
    for grade in student_grades.values():
        if grade in grade_scale:
            total += grade_scale[grade]
        else:
            print(f"Warning: Unknown grade '{grade}' found. Ignored in calculation.")
    
    average = total / len(student_grades)
    return average 
print(student_grades)
print(average_grades(student_grades)) 