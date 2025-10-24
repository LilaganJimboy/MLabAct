# student_records.py
import pickle


students = {
    1: {"name": "Alice", "grade": "A", "major": "CS"},
    2: {"name": "Bob", "grade": "B+", "major": "IT"},
}

# --- Functions for Pickle Operations ---
def save_records(filename):
    with open(filename, 'wb') as file:
        pickle.dump(students, file)
    print(f"Saved records to {filename}")

def load_records(filename):
    try:
        with open(filename, 'rb') as file:
            data = pickle.load(file)
            print(f"Loaded records from {filename}")
            return data
    except FileNotFoundError:
        print("Error: File not found.")
        return {}

def export_to_text(filename, data):
    with open(filename, 'w') as file:
        for sid, info in data.items():
            file.write(f"ID: {sid}, Name: {info['name']}, Grade: {info['grade']}, Major: {info['major']}\n")
    print(f"Exported data to {filename}")

# Test
save_records("students.pkl")
loaded_data = load_records("students.pkl")
export_to_text("students.txt", loaded_data)

# Task 4.2: File Operations Practice
try:
    with open("example.txt", 'w') as f:
        f.write("This is a new file.\n")
    with open("example.txt", 'a') as f:
        f.write("Appending new line.\n")
    with open("example.txt", 'r') as f:
        print("\nFile Content:\n" + f.read())
except FileNotFoundError:
    print("File not found.")
    