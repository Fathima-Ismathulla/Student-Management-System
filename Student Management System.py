
students = [
        {   "id": "S01",
             "name": "Fathima",
             "marks": 70
         },
        {
            "id": "S02",
            "name": "fathima",
            "marks": 60
         },
        {
            "id":"S03",
            "name": "FATHIMA",
            "marks": 50
         }
    ]

# 1. Add Student
def add_student():

    # Validate Student ID

    student_id = input("Enter Student ID: ")

    if student_id.startswith("S") and student_id[1:].isdigit():
        print("Valid Student ID")
    else:
        print("Invalid Student ID")
        return

    # Check duplicate ID

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    student_name = input("Enter Student Name: ")

    try:
        student_marks = float(input("Enter Marks: "))
    except ValueError:
        print("Please enter valid numbers!")
        return
    
    # Validate Marks

    if 0 <= student_marks <= 100:
        print("Valid Marks")
    else:
        print("Marks must be between 0 and 100")
        return

    # Store student details

    student = {
        "id": student_id,
        "name": student_name,
        "marks": student_marks
    }

    students.append(student)

    print("Student added successfully!")


# 2. View Students

def view_students():

    if len(students) == 0:
        print("No student records found")
        return

    print("\nID      Name        Marks")
    print("-------------------------------")

    for student in students:
            print("{:<8}{:<12}{}".format(
                student["id"],
                student["name"],
                student["marks"]
            ))


# 3. Search Student

def search_student():

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("\nStudent Found!")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Marks:", student["marks"])

            return

    print("Student not found!")


# 3. Update Marks

def update_marks():

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            try:
                new_marks = float(input("Enter New Marks: "))
            except ValueError:
                print("Please enter valid numbers!")
                return

            if 0 <= new_marks <= 100:

                print("Valid Marks")

                student["marks"] = new_marks

                print("\nMarks updated successfully!")

            else:
                print("Marks must be between 0 and 100")

            return

    print("Student not found!")


# 5. Delete Student

def delete_student():

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            print("\nStudent deleted successfully!")

            return

    print("Student not found!")


# 6. Calculate Grade

def calculate_grade(marks):

    if marks >= 90:
        return "A"

    elif marks >= 80:
        return "B"

    elif marks >= 70:
        return "C"

    elif marks >= 60:
        return "D"

    else:
        return "F"


# 6. Display Grade Report

def display_grade_report():

    if len(students) == 0:
        print("No student records found")
        return

    print("\n========== GRADE REPORT ==========")

    print("{:<8}{:<12}{:<9}{}".format(
        "ID", "Name", "Marks", "Grade"
    ))

    print("----------------------------------")

    for student in students:

        grade = calculate_grade(student["marks"])

        print("{:<8}{:<12}{:<9}{}".format(
            student["id"],
            student["name"],
            student["marks"],
            grade
        ))


# 7. Calculate Average

def calculate_average():

    if len(students) == 0:
        print("No student records found")
        return

    total = 0

    for student in students:
        total += student["marks"]

    average = total / len(students)

    print("\nAverage Marks:", round(average, 2))


# 8. Top Performer

def show_top_performer():

    if len(students) == 0:
        print("No student records found")
        return

    top_student = max(students, key=lambda s: s["marks"])

    print("\n========== TOP PERFORMER ==========")

    print("Student ID:", top_student["id"])
    print("Name:", top_student["name"])
    print("Marks:", top_student["marks"])
    print("Grade:", calculate_grade(top_student["marks"]))

    print("-----------------------------------")


# 9. Main Function

def main():

    while True:

        print("\n===============================")        
        print("== STUDENT MANAGEMENT SYSTEM ==")
        print("===============================")

        print("\n1. Add Student")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Update Student Marks")
        print("5. Delete Student")
        print("6. Display Grade Report")
        print("7. Calculate Average Marks")
        print("8. Show Top Performer")
        print("9. Exit Application")

        print("\n-------------------------------")
        
        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_marks()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            display_grade_report()

        elif choice == "7":
            calculate_average()

        elif choice == "8":
            show_top_performer()

        elif choice == "9":
            print("\n==============================================")
            print("Thank you for using Student Management System!")
            print("==============================================")
            print("\n Exiting application..")
            break

        else:
            print("Invalid choice! Please Try again.")  

  
main()

