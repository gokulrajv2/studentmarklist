"""Student Grade Management System.

Calculates totals, averages, grades, and pass/fail status for five subjects.
"""
SUBJECTS = ("Python", "Artificial Intelligence", "Machine Learning", "Excel", "Data Analysis")
PASS_MARK = 35


def read_mark(subject):
    """Read and validate a mark between 0 and 100."""
    while True:
        try:
            mark = float(input(f"{subject}: "))
            if 0 <= mark <= 100:
                return mark
            print("Please enter a mark from 0 to 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_grade(average):
    """Return a letter grade based on the average."""
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"


def main():
    print("=" * 40)
    print("       STUDENT GRADE MANAGEMENT")
    print("=" * 40)

    name = input("Enter student name: ").strip()
    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    roll_no = input("Enter roll number: ").strip()

    print("\nEnter marks out of 100:")
    marks = {subject: read_mark(subject) for subject in SUBJECTS}

    total = sum(marks.values())
    average = total / len(SUBJECTS)
    grade = get_grade(average)
    result = "PASS" if all(mark >= PASS_MARK for mark in marks.values()) else "FAIL"

    print("\n" + "=" * 40)
    print("             STUDENT REPORT")
    print("=" * 40)
    print(f"Student Name : {name}")
    print(f"Roll Number  : {roll_no or 'Not provided'}")
    for subject, mark in marks.items():
        print(f"{subject:<24}: {mark:>6.1f}")
    print("-" * 40)
    print(f"Total Marks  : {total:.1f} / 500")
    print(f"Average      : {average:.2f}%")
    print(f"Grade        : {grade}")
    print(f"Result       : {result}")
    print("=" * 40)


if __name__ == "__main__":
    main()
