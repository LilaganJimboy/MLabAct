# student_grades.py
# Task 1.1: Student Grade Manager

student_names = []
student_grades = []

def add_student(name, grade):
    student_names.append(name)
    student_grades.append(grade)
    print(f"Added {name} with grade {grade}")

def display_students():
    print("\nStudent Grades:")
    for name, grade in zip(student_names, student_grades):
        print(f"{name}: {grade}")

def average_grade():
    if student_grades:
        return sum(student_grades) / len(student_grades)
    return 0

def highest_grade():
    if student_grades:
        return max(student_grades)
    return None

# Test the functions
add_student("Alice", 85)
add_student("Bob", 92)
add_student("Charlie", 78)

display_students()
print(f"\nAverage Grade: {average_grade():.1f}")
print(f"Highest Grade: {highest_grade()}")

# Task 1.2: List Operations Practice
numbers = [5, 2, 8, 1, 9, 3]
print("\nOriginal List:", numbers)

numbers.sort()
print("Sorted List:", numbers)
print("Sum:", sum(numbers))
print("Average:", sum(numbers)/len(numbers))
print("Max:", max(numbers))
print("Min:", min(numbers))
print("Length:", len(numbers))
