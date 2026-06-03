import os
from datetime import datetime

FILENAME = "students.txt"

# ================================
# 1. ADD A STUDENT
# ================================
def add_student(name, grade):
    if not grade.isdigit():
        print("❌ Grade must be a number!")
        return
    if int(grade) < 0 or int(grade) > 100:
        print("❌ Grade must be between 0 and 100!")
        return
        
    with open(FILENAME, "a") as f:
        date = datetime.now().strftime("%Y-%m-%d")
        f.write(f"{name},{grade},{date}\n")
    print(f"✅ Added: {name} with grade {grade}")

# ================================
# 2. READ ALL STUDENTS
# ================================
def view_all_students():
    if not os.path.exists(FILENAME):
        print("❌ No students found!")
        return

    with open(FILENAME, "r") as f:
        lines = f.read().splitlines()
        lines = [line for line in lines if line.strip()]  # ✅ skip empty lines

        if not lines:
            print("No records found!")
            return

        print("\n📋 All Students:")
        print("-" * 35)
        for line in lines:
            name, grade, date = line.split(",")
            print(f"👤 {name:<15} Grade: {grade:<5} Date: {date}")
        print("-" * 35)
# ================================
# 3. CALCULATE AVERAGE GRADE
# ================================
def average_grade():
    if not os.path.exists(FILENAME):
        print("❌ No students found!")
        return

    with open(FILENAME, "r") as f:
        lines = f.read().splitlines()

        # Remove empty lines
        lines = [line for line in lines if line.strip()]

        if not lines:
            print("No records!")
            return

        total = 0
        for line in lines:
            name, grade, date = line.split(",")
            if grade.isdigit():          # ✅ only add valid grades
                total += int(grade)

        avg = total / len(lines)
        print(f"\n📊 Average Grade: {avg:.2f}")
        print(f"📊 Total Students: {len(lines)}")

# ================================
# 4. SEARCH A STUDENT
# ================================
def search_student(search_name):
    if not os.path.exists(FILENAME):
        print("❌ No students found!")
        return

    found = False
    with open(FILENAME, "r") as f:
        lines = f.read().splitlines()

        for line in lines:
            name, grade, date = line.split(",")
            if name.lower() == search_name.lower():
                print(f"\n✅ Found!")
                print(f"👤 Name  : {name}")
                print(f"📝 Grade : {grade}")
                print(f"📅 Date  : {date}")
                found = True

    if not found:
        print(f"❌ Student '{search_name}' not found!")

# ================================
# 5. DELETE A STUDENT
# ================================
def delete_student(delete_name):
    if not os.path.exists(FILENAME):
        print("❌ No students found!")
        return

    with open(FILENAME, "r") as f:
        lines = f.read().splitlines()

    # Keep all lines EXCEPT the deleted student
    new_lines = []
    deleted = False

    for line in lines:
        name, grade, date = line.split(",")
        if name.lower() == delete_name.lower():
            deleted = True
            print(f"🗑️ Deleted: {name}")
        else:
            new_lines.append(line)

    # Write remaining students back to file
    with open(FILENAME, "w") as f:
        for line in new_lines:
            f.write(line + "\n")

    if not deleted:
        print(f"❌ Student '{delete_name}' not found!")

# ================================
# MAIN MENU
# ================================
def main():
    while True:
        print("""
    ================================
    📚 Student Grade Manager
    ================================
    1. Add Student
    2. View All Students
    3. Average Grade
    4. Search Student
    5. Delete Student
    6. Exit
    ================================
        """)

        choice = input("Enter choice (1-6): ")

        if choice == "1":
            name = input("Enter student name: ")
            grade = input("Enter grade (0-100): ")
            add_student(name, grade)

        elif choice == "2":
            view_all_students()

        elif choice == "3":
            average_grade()

        elif choice == "4":
            name = input("Enter name to search: ")
            search_student(name)

        elif choice == "5":
            name = input("Enter name to delete: ")
            delete_student(name)

        elif choice == "6":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice!")

# Run the program
main()
