import os
DATA_FILE = 'student.txt'
def load_students():
    global students
    students = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            for line in f:
                name,student_id,grade=line.split(",")
                students.append({"name:":name,"student_id:":int(student_id),"grade:":int(grade)})
    return students
def save_students(students):
    with open(DATA_FILE, 'w') as f:
        for student in students:
            f.write(f"{student['name']},{student['id']},{student['grade']}\n")
def add_student(student):
    print("\n" + "=" * 30)
    print("\nadd student")
    print("=" * 30)
    name=input("Please enter student's name:")
    student_id=input("Please enter student's id:")
    for student in students:
        if student["id"] == student_id:
            print("Error: This student ID already exists!")
            return
    try:
        grade = int(input("Please enter student's grade: "))
        if grade < 0 or grade > 100:
            print("Error: Grade must be between 0-100!")
            return
    except ValueError:
        print("Error: Please enter a valid integer for grade!")
        return
    students.append({"name": name, "id": student_id, "grade": grade})
    save_students(students)
    print(f"student {name} added successfully")
def search_student(students):
    print("\n" + "=" * 30)
    print("\nsearch student")
    print("=" * 30)
    keyword = input("Please enter the student's name or id: ").lower()
    found = []
    for student in students:
        if keyword in student["name"].lower() or keyword in student["id"].lower():
            found.append(student)
    if found:
        print("Found the following student:")
        for s in found:
            print(f"name: {s['name']}, id: {s['id']}, grade: {s['grade']}")
    else:
        print("No student found.")
def update_student(students):
    print("\n" + "=" * 30)
    print("\nUpdate Grade")
    print("=" * 30)
    student_id = input("Please enter student ID to update grade: ")
    for student in students:
        if student["id"] == student_id:
            try:
                new_grade = int(input(f"Please enter new grade for student {student['name']}: "))
                if 0 <= new_grade <= 100:
                    student["grade"] = new_grade
                    save_students(students)
                    print("Grade updated successfully!")
                else:
                    print("Error:Grade must be between 0-100!")
            except ValueError:
                print("Error:Please enter a valid integer!")
            return
    print("Error: Student ID not found.")
def delete_student(students):
    print("\n" + "=" * 30)
    print("\nDelete Grade")
    print("=" * 30)
    student_id = input("Please enter student ID to delete: ")
    for i, student in enumerate(students):
        if student["id"] == student_id:
            confirm = input(f"Are you sure you want to delete student {student['name']}'s grade? (yes/no): ")
            if confirm.lower() == 'yes':
                del students[i]
                save_students(students)
                print("Grade deleted successfully!")
            return
    print("Error: Student ID not found.")
def calculate_statistics(students):
    print("\n" + "=" * 30)
    print("\nStatistics")
    print("=" * 30)
    if not students:
        print("No student data available.")
        return
    grades = [s["grade"] for s in students]
    average = sum(grades) / len(grades)
    highest = max(grades)
    lowest = min(grades)
    print(f"Total students: {len(students)}")
    print(f"Average grade: {average:.2f}")
    print(f"Highest grade: {highest}")
    print(f"Lowest grade: {lowest}")
def display_menu():
    print("\n" + "="*30)
    print("Student Grade Management System")
    print("="*30)
    print("1.Add Student")
    print("2.Search Student")
    print("3.Update Grade")
    print("4.Delete Grade")
    print("5.Show Statistics")
    print("6.Show All Students")
    print("7.Exit System")
    print("-"*30)
def display_all_students(students):
    print("\nAll Students List")
    if not students:
        print("No student data available.")
        return
    for student in students:
        print(f"  Name: {student['name']}, ID: {student['id']}, Grade: {student['grade']}")
def main():
    students = load_students()
    while True:
        display_menu()
        choice = input("Please select operation (1-7): ")
        if choice == '1':
            add_student(students)
        elif choice == '2':
            search_student(students)
        elif choice == '3':
            update_student(students)
        elif choice == '4':
            delete_student(students)
        elif choice == '5':
            calculate_statistics(students)
        elif choice == '6':
            display_all_students(students)
        elif choice == '7':
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Invalid selection, please try again.")
if __name__ == "__main__":
    main()
