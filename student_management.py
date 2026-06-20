students = []

while True:
    print("\n----- MENU -----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    # Add Student
    if choice == "1":
        try:
            name = input("Enter name: ")
            marks = int(input("Enter marks: "))

            student = {
                "name": name,
                "marks": marks
            }

            students.append(student)

            print("Student added successfully")

        except ValueError:
            print("Please enter valid marks")

    # View Students
    elif choice == "2":

        if len(students) == 0:
            print("No students found")

        else:
            for student in students:
                print("\nName:", student["name"])
                print("Marks:", student["marks"])
                print("----------------")

    # Search Student
    elif choice == "3":

        search_name = input("Enter student name: ")

        found = False

        for student in students:
            if student["name"].lower() == search_name.lower():

                print("\nStudent Found")
                print("Name:", student["name"])
                print("Marks:", student["marks"])

                found = True
                break

        if found == False:
            print("Student not found")

    # Delete Student
    elif choice == "4":

        delete_name = input("Enter student name to delete: ")

        found = False

        for student in students:
            if student["name"].lower() == delete_name.lower():

                students.remove(student)

                print("Student deleted successfully")

                found = True
                break

        if found == False:
            print("Student not found")

    # Exit
    elif choice == "5":
        print("Program closed")
        break

    else:
        print("Invalid choice")