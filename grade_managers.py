SUBJECTS = ["Maths", "Science", "Social", "English", "Computers"]
MAX_MARK = 100


def get_grade(score):
    """Returns grade based on inclusive boundaries."""
    if 90 <= score <= 100:
        return "A"
    elif 80 <= score < 90:
        return "B"
    elif 70 <= score < 80:
        return "C"
    elif 60 <= score < 70:
        return "D"
    else:
        return "E"


def get_valid_mark(subject):
    """Prompts the user for a valid mark between 0 and MAX_MARK."""
    while True:
        try:
            mark = float(input(f"  Enter {subject} mark (0-{MAX_MARK}): "))
            if 0 <= mark <= MAX_MARK:
                return mark
            else:
                print(f"  Invalid input! Please enter a mark between 0 and {MAX_MARK}.")
        except ValueError:
            print("  Invalid input! Please enter a numeric value.")


def get_num_students():
    """Prompts the user for a positive integer number of students."""
    while True:
        try:
            n = int(input("Enter the number of students: "))
            if n > 0:
                return n
            else:
                print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input! Please enter a whole number.")


def main():
    students = []
    num_students = get_num_students()
    max_total = len(SUBJECTS) * MAX_MARK

    for i in range(1, num_students + 1):
        print(f"\n--- Student {i} ---")
        name = input("  Enter student name: ").strip()
        while not name:
            name = input("  Name cannot be empty. Enter student name: ").strip()

        marks = {}
        for subject in SUBJECTS:
            marks[subject] = get_valid_mark(subject)

        total = sum(marks.values())
        percentage = (total / max_total) * 100
        grade = get_grade(percentage)

        students.append({
            "name": name,
            "marks": marks,
            "total": total,
            "percentage": percentage,
            "grade": grade,
        })

    # Table formatting
    header = (
        f"{'Name':<16}"
        + "".join(f"{sub:>10}" for sub in SUBJECTS)
        + f"{'Total':>10}{'Avg %':>9}{'Grade':>7}"
    )
    divider = "=" * len(header)

    print("\n" + divider)
    print("STUDENT GRADE REPORT".center(len(header)))
    print(divider)
    print(header)
    print("-" * len(header))

    for s in students:
        row = (
            f"{s['name']:<16}"
            + "".join(f"{s['marks'][sub]:>10.1f}" for sub in SUBJECTS)
            + f"{s['total']:>10.1f}{s['percentage']:>8.1f}%{s['grade']:>7}"
        )
        print(row)

    print(divider)

    # Class statistics (based on student totals and percentages)
    totals = [s["total"] for s in students]
    percentages = [s["percentage"] for s in students]
    all_subject_marks = [mark for s in students for mark in s["marks"].values()]

    class_avg_pct = sum(percentages) / len(percentages)
    highest_student = max(students, key=lambda x: x["total"])
    lowest_student = min(students, key=lambda x: x["total"])

    print(f"Class Average Percentage : {class_avg_pct:.2f}% (Grade: {get_grade(class_avg_pct)})")
    print(f"Highest Total Mark       : {highest_student['total']:.1f}/{max_total} ({highest_student['name']})")
    print(f"Lowest Total Mark        : {lowest_student['total']:.1f}/{max_total} ({lowest_student['name']})")
    print(f"Highest Individual Mark  : {max(all_subject_marks):.1f}/{MAX_MARK}")
    print(f"Lowest Individual Mark   : {min(all_subject_marks):.1f}/{MAX_MARK}")
    print(divider)


if __name__ == "__main__":
    main()