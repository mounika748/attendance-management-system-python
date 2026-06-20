students = {
    "Mounika": "Not Marked",
    "Ravi": "Not Marked",
    "Priya": "Not Marked",
    "Rahul": "Not Marked",
    "Sneha": "Not Marked",
    "Kiran": "Not Marked",
    "Anjali": "Not Marked",
    "Arjun": "Not Marked",
    "Pooja": "Not Marked",
    "Nikhil": "Not Marked"
}

while True:

    print("\n===== ATTENDANCE MANAGEMENT SYSTEM =====")
    print("1. View Students")
    print("2. Mark Present")
    print("3. Mark Absent")
    print("4. Search Student")
    print("5. Attendance Report")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\nStudents List")
        for name in students:
            print(name)

    elif choice == "2":

        name = input("Enter student name: ")

        if name in students:
            students[name] = "Present"
            print("Attendance Marked Successfully!")
        else:
            print("Student Not Found!")

    elif choice == "3":

        name = input("Enter student name: ")

        if name in students:
            students[name] = "Absent"
            print("Attendance Marked Successfully!")
        else:
            print("Student Not Found!")

    elif choice == "4":

        name = input("Enter student name: ")

        if name in students:
            print(name, "-", students[name])
        else:
            print("Student Not Found!")

    elif choice == "5":

        print("\nAttendance Report")

        for name, status in students.items():
            print(name, "-", status)

    elif choice == "6":

        print("Thank You!")
        break

    else:

        print("Invalid Choice!")