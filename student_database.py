# student_database.py

students = {}

def add_student(student_id, name, grade, major):
    students[student_id] = {'name': name, 'grade': grade, 'major': major}
    print(f"Added student {name} with ID {student_id}")

def get_student(student_id):
    return students.get(student_id, "Student not found.")

def update_grade(student_id, new_grade):
    if student_id in students:
        students[student_id]['grade'] = new_grade
        print(f"Updated {students[student_id]['name']}'s grade to {new_grade}")
    else:
        print("Student not found.")

def display_all():
    print("\nAll Students:")
    for sid, info in students.items():
        print(f"ID: {sid} | Name: {info['name']} | Grade: {info['grade']} | Major: {info['major']}")

# Test
add_student(101, "Alice", "A", "Computer Science")
add_student(102, "Bob", "B", "Information Tech")
add_student(103, "Charlie", "A", "Data Science")

display_all()
update_grade(102, "A-")
print(get_student(102))

# Task 3.2: Word Frequency Counter
text = "Python is fun and powerful. Fun makes Python enjoyable and easy."
text = text.lower().replace(".", "")
words = text.split()

word_freq = {}
for word in words:
    word_freq[word] = word_freq.get(word, 0) + 1

print("\nWord Frequencies:", word_freq)
sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
print("Sorted by frequency:", sorted_words)
print("Most common word:", sorted_words[0][0])
