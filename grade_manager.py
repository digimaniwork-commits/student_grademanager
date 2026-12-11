
# Student Grade Manager

students = []


# Function 1: Calculate grade
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Function 2: Add student
def add_student():

    # Validate student name
    while True:
        name = input("Enter student name: ").strip()

        if name:
            break
        else:
            print("Name cannot be empty.")

    # Validate student mark
    while True:
        try:
            mark = int(input("Enter student mark (0-100): "))

            if 0 <= mark <= 100:
                break
            else:
                print("Mark must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid whole number.")

    # Calculate grade
    grade = get_grade(mark)

    # Create student dictionary
    student = {
        "name": name,
        "mark": mark,
        "grade": grade
    }

    # Store student
    students.append(student)

    print("Student added successfully!")


# Function 3: Display results and statistics
def show_results():

    if not students:
        print("No students added yet.")
        return

    # Calculate table width
    width = max(20, max(len(s["name"]) for s in students))

    print("\nSTUDENT RESULTS")
    print("-" * (width + 18))

    # Table headings
    print(f"{'Name':<{width}} {'Mark':>8} {'Grade':>8}")

    print("-" * (width + 18))

    # Display student records
    for student in students:
        print(
            f"{student['name']:<{width}} "
            f"{student['mark']:>8} "
            f"{student['grade']:>8}"
        )

    print("-" * (width + 18))

    # Calculate class statistics
    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print(f"Total students : {len(students)}")
    print(f"Class average  : {average:.2f}")
    print(f"Highest mark   : {highest}")
    print(f"Lowest mark    : {lowest}")


# Function 4: Main menu
def main():

    while True:

        print("\n===== STUDENT GRADE MANAGER =====")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Quit")

        choice = input("Enter your choice: ").strip().lower()

        if choice in ("1", "add"):
            add_student()

        elif choice in ("2", "show"):
            show_results()

        elif choice in ("3", "quit"):
            print("Thank you! Goodbye.")
            break

        else:
            print("Invalid choice. Please try again.")


# Start the program
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed safely.")
