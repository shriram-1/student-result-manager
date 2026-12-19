students = {}

while True:
    print("\n----------- STUDENT MANAGER APP -----------")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice: ").strip()

    # Add student

    if choice == "1":
        name = input("Enter student name: ").strip().title()
        if not name:
            print("Name cannot be empty.")
            continue

        try:
            marks = int(input("Enter marks (0-100): "))
            if not (0 <= marks <= 100):
                print("Please enter marks between 0 and 100.")
                continue
        except ValueError:
            print("Invalid marks! Please enter a whole number.")
            continue

        students[name] = marks
        print(f"{name} successfully added!")

    # View student
    elif choice == "2":
        if not students:
            print("No student found!")
        else:
            for name, marks in students.items():
                status = "PASS" if marks >= 40 else "FAIL"
                print(f"{name} : {marks} ({status})")

    # check result
    elif choice == "3":
        name = input("Enter student name: ").strip().title()
        if name in students:
            marks = students[name]
            status = "PASS" if marks >= 40 else "FAIL"
            print(f"{name} - Marks: {marks} | Result: {status}")
        else:
            print("Student not found!")

    # Exit
    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid input. Please choose between 1 and 4.")