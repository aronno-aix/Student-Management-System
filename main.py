# STUDENT MANAGEMENT SYSTEM

students = []


# 1. ADD STUDENT

def add_student():

    print("\n===== ADD STUDENT =====")

    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    department = input("Enter department: ")
    cgpa = input("Enter CGPA: ")

    student = {
        "name": name,
        "roll": roll,
        "department": department,
        "cgpa": cgpa
    }

    students.append(student)

    print("\nStudent added successfully!")


# 2. VIEW STUDENTS

def view_students():

    print("\n===== ALL STUDENTS =====")

    if len(students) == 0:

        print("No students found!")

    else:

        for student in students:

            print("\nName:", student["name"])
            print("Roll:", student["roll"])
            print("Department:", student["department"])
            print("CGPA:", student["cgpa"])
            print("------------------------")


# 3. SEARCH STUDENT

def search_student():

    print("\n===== SEARCH STUDENT =====")

    search_roll = input("Enter roll number: ")

    found = False

    for student in students:

        if student["roll"] == search_roll:

            print("\nStudent Found!")

            print("Name:", student["name"])
            print("Roll:", student["roll"])
            print("Department:", student["department"])
            print("CGPA:", student["cgpa"])

            found = True

    if found == False:

        print("Student not found!")


# 4. MAIN MENU

def main():

    while True:

        print("\n==============================")
        print("    STUDENT MANAGEMENT SYSTEM")
        print("==============================")

        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            add_student()

        elif choice == "2":

            view_students()

        elif choice == "3":

            search_student()

        elif choice == "4":

            print("Thank you for using Student Management System!")
            break

        else:

            print("Invalid choice! Try again!")


# PROGRAM START

main()
