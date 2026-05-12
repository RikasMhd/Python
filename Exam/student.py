student_info=("Rikas",25,"A",["Maths","English","Science"])
def display_student_info(student_info):
    name,age,grade,subject=student_info
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Grade: {grade}")
    for sub in subject:
        print(f"Subjects : {sub}")

display_student_info(student_info)

def update_subjects(student_info,new_subject):
    name,age,grade,subject=student_info
    subject=subject+[new_subject]
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Grade: {grade}")
    for sub in subject:
        print(f"Subjects : {sub}")

update_subjects(student_info,"Tamil")

# Sample list of student_info tuples
students = [("Rikas", 25, "A", ["Maths","English","Science"]),("Sara", 22, "B", ["Maths","History"]),("John", 24, "A", ["Physics","Chemistry"])]

# Function to calculate average age
def calculate_average_age(students):
    total_age = 0
    for student in students:
        # Each student tuple: (name, age, grade, subjects)
        name, age, grade, subjects = student
        total_age += age
    # Average age = sum of ages / number of students
    average = total_age / len(students)
    return average

# Test the function
avg_age = calculate_average_age(students)
print(f"Average Age of Students: {avg_age}")