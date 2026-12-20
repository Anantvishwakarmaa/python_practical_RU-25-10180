# Name: Anant Vishwakarma
# ERP: RU-25-10180
# Unit: 1
# Question: 1.3 - Immutable Student Gradebook Analytics


def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"


def read_marks(subject_no):
    while True:
        try:
            m = float(input(f"  Marks in subject {subject_no} (0-100): "))
            if 0 <= m <= 100:
                return m
            print("  Marks must be between 0 and 100.")
        except ValueError:
            print("  Invalid number, try again.")


def main():
    n = int(input("Enter number of students: "))
    students = []
    for i in range(1, n + 1):
        print(f"\nStudent {i}")
        roll = input("  Roll no: ")
        name = input("  Name: ")
        marks = tuple(read_marks(s) for s in range(1, 5))
        students.append((roll, name, marks))
    students = tuple(students)

    results = []
    for roll, name, (m1, m2, m3, m4) in students:
        total = m1 + m2 + m3 + m4
        pct = total / 4
        passed_all = all(m >= 40 for m in (m1, m2, m3, m4))
        results.append((roll, name, (m1, m2, m3, m4), total, pct, get_grade(pct), passed_all))
    results = tuple(results)

    print("\n" + "=" * 78)
    print(f"{'Roll':<8}{'Name':<15}{'M1':>6}{'M2':>6}{'M3':>6}{'M4':>6}{'Total':>8}{'%':>8}{'Grade':>7}")
    print("-" * 78)
    for roll, name, marks, total, pct, grade, _ in results:
        m1, m2, m3, m4 = marks
        print(f"{roll:<8}{name:<15}{m1:>6.1f}{m2:>6.1f}{m3:>6.1f}{m4:>6.1f}{total:>8.1f}{pct:>8.2f}{grade:>7}")
    print("=" * 78)

    topper = max(results, key=lambda r: r[4])
    lowest = min(results, key=lambda r: r[4])
    print(f"Class Topper  : {topper[1]} ({topper[4]:.2f}%)")
    print(f"Lowest Scorer : {lowest[1]} ({lowest[4]:.2f}%)")

    print("\nSubject-wise averages:")
    for s in range(4):
        avg = sum(r[2][s] for r in results) / len(results)
        print(f"  Subject {s + 1}: {avg:.2f}")

    passed = sum(1 for r in results if r[6])
    print(f"\nStudents passing all subjects: {passed} of {len(results)}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[4], reverse=True))
    print("\nRanked names (by percentage):", ranked)
    for rank, name in enumerate(ranked, start=1):
        print(f"  Rank {rank}: {name}")


if __name__ == "__main__":
    main()