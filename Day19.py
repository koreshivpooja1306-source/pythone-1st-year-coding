# Student Managment System Using File Handling

FILE_NAME = "students.txt"

def read_students():
    """Read student records from the file."""
    students = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split(",")

                if len(parts) == 3:
                    student = {
                        "roll": parts[0],
                        "name": parts[1],
                        "marks": float(parts[2])
                    }
                    students.append(student)

    except FileNotFoundError:
        pass  

    return students

def save_students(students):
    """Save all student records to the file."""
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(
                student["roll"] + ","
                + student["name"] + ","
                + str(student["marks"]) + "\n"
            )

def add_students():
    students = read_students()

    try:
        number = int(input("How many students do you want to add? "))
    except ValueError:
        print("Please enter a whole number.")
        return

    for i in range(number):
        print("\nStudent", i + 1)
        roll = input("Roll number: ").strip()
        already_exists = False
        for student in students:
            if student["roll"] == roll:
                already_exists = True
                break

        if already_exists:
            print("That roll number already exists. Student not added.")
            continue

        name = input("Name: ").strip()

        try:
            marks = float(input("Marks: "))
        except ValueError:
            print("Invalid marks. Student not added.")
            continue

        students.append({
            "roll": roll,
            "name": name,
            "marks": marks
        })

    save_students(students)
    print("\nStudent records saved.")

def display_students():
    students = read_students()

    if not students:
        print("No student records found.")
        return

    print("\nRoll No\tName\t\tMarks")
    for student in students:
        print(
            student["roll"], "\t",
            student["name"], "\t\t",
            student["marks"]
        )

def search_student():
    roll = input("Enter the roll number to search: ").strip()
    students = read_students()
    for student in students:
        if student["roll"] == roll:
            print("\nStudent found!")
            print("Roll number:", student["roll"])
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            return
    print("Student not found.")

def generate_merit_list():
    students = read_students()

    if not students:
        print("No student records found.")
        return

    # Sort from highest marks to lowest marks.
    students.sort(key=lambda student: student["marks"], reverse=True)

    print("\nMERIT LIST")
    print("Rank\tRoll No\tName\t\tMarks")
    print("----------------------------------------")

    for rank, student in enumerate(students, start=1):
        print(
            rank, "\t",
            student["roll"], "\t",
            student["name"], "\t\t",
            student["marks"]
        )

def update_student():
    roll = input("Enter the roll number to update: ").strip()
    students = read_students()

    for student in students:
        if student["roll"] == roll:
            print("Student:", student["name"])
            print("Current marks:", student["marks"])

            try:
                student["marks"] = float(input("Enter new marks: "))
            except ValueError:
                print("Invalid marks. Record was not updated.")
                return

            save_students(students)
            print("Student record updated.")
            return

    print("Student not found.")


def display_highest_and_lowest():
    students = read_students()

    if not students:
        print("No student records found.")
        return

    highest = max(students, key=lambda student: student["marks"])
    lowest = min(students, key=lambda student: student["marks"])

    print("\nHighest scorer:")
    print(highest["name"], "-", highest["marks"], "marks")

    print("\nLowest scorer:")
    print(lowest["name"], "-", lowest["marks"], "marks")


def display_top_three():
    students = read_students()

    if not students:
        print("No student records found.")
        return

    students.sort(key=lambda student: student["marks"], reverse=True)

    print("\nTOP THREE STUDENTS")
    for rank, student in enumerate(students[:3], start=1):
        print(
            rank, ".",
            student["name"],
            "(Roll:", student["roll"] + ",",
            "Marks:", student["marks"], ")"
        )
def main():
    while True:
        print("\n===== STUDENT PERFORMANCE SYSTEM =====")
        print("1. Add student records")
        print("2. Display all students")
        print("3. Search by roll number")
        print("4. Generate merit list")
        print("5. Update student marks")
        print("6. Display highest and lowest scorers")
        print("7. Display top three students")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_students()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            generate_merit_list()
        elif choice == "5":
            update_student()
        elif choice == "6":
            display_highest_and_lowest()
        elif choice == "7":
            display_top_three()
        elif choice == "8":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")
main()

