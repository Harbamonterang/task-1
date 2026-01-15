import sys

MAX_STUDENTS = 100
NUM_SUBJECTS = 5
TABLE_COLS = 8  # M1 M2 M3 M4 M5 Total Percent GradeIndex

class Student:
    def __init__(self):
        self.id = ""
        self.name = ""
        self.marks = [0] * NUM_SUBJECTS
        self.total = 0
        self.percent = 0.0
        self.grade = ""
        self.cgpa = 0.0


def cgpa_from_grade(grade):
    grade_map = {
        "O": 10.0, "A+": 9.0, "A": 8.0,
        "B+": 7.0, "B": 6.0, "C": 5.0,
        "D": 4.0
    }
    return grade_map.get(grade, 0.0)


def get_grade_index(grade):
    grade_order = ["O", "A+", "A", "B+", "B", "C", "D", "F"]
    try:
        return grade_order.index(grade)
    except ValueError:
        return 7  # F


def assign_grade(student):
    p = student.percent
    if p >= 90:
        student.grade = "O"
    elif p >= 85:
        student.grade = "A+"
    elif p >= 75:
        student.grade = "A"
    elif p >= 65:
        student.grade = "B+"
    elif p >= 60:
        student.grade = "B"
    elif p >= 55:
        student.grade = "C"
    elif p >= 50:
        student.grade = "D"
    else:
        student.grade = "F"
    
    student.cgpa = cgpa_from_grade(student.grade)


def main():
    students = [Student() for _ in range(MAX_STUDENTS)]
    table = [[0] * TABLE_COLS for _ in range(MAX_STUDENTS)]
    grade_count = [0] * 8  # O, A+, A, B+, B, C, D, F

    try:
        with open("students.txt", "r") as file:
            n = int(file.readline().strip())

            if n > MAX_STUDENTS or n <= 0:
                print("Invalid number of students")
                return

            for i in range(n):
                line = file.readline().strip().split()
                students[i].id = line[0]
                students[i].name = line[1]

                marks_start = 2
                students[i].total = 0

                for j in range(NUM_SUBJECTS):
                    m = int(line[marks_start + j])
                    students[i].marks[j] = m
                    students[i].total += m

                students[i].percent = students[i].total / NUM_SUBJECTS
                assign_grade(students[i])

                # fill table
                for j in range(NUM_SUBJECTS):
                    table[i][j] = students[i].marks[j]
                table[i][5] = students[i].total
                table[i][6] = int(students[i].percent)
                table[i][7] = get_grade_index(students[i].grade)

    except FileNotFoundError:
        print("Error: students.txt file not found")
        return
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    # Statistics
    avg_percent = 0.0
    highest = lowest = students[0].percent

    print("\n" + "="*70)
    print("                STUDENT ACADEMIC PERFORMANCE REPORT")
    print("="*70)
    print(f"{'ID':<10} {'Name':<12} {'M1':>4} {'M2':>4} {'M3':>4} {'M4':>4} {'M5':>4} {'Total':>6} {'%':>5} {'Grade':<5}")
    print("-"*70)

    for i in range(n):
        print(f"{students[i].id:<10} {students[i].name:<12}", end=" ")
        for j in range(NUM_SUBJECTS):
            print(f"{table[i][j]:4}", end=" ")
        print(f"{table[i][5]:6} {table[i][6]:5} {students[i].grade:>5}")

        avg_percent += students[i].percent
        highest = max(highest, students[i].percent)
        lowest = min(lowest, students[i].percent)
        grade_count[table[i][7]] += 1

    avg_percent /= n

    print("-"*70)
    print(f"\nClass Average Percentage  : {avg_percent:.2f}")
    print(f"Highest Percentage        : {highest:.2f}")
    print(f"Lowest Percentage         : {lowest:.2f}")

    print("\nGrade Distribution:")
    grades = ["O", "A+", "A", "B+", "B", "C", "D", "F"]
    for i in range(8):
        print(f"{grades[i]}: {grade_count[i]}", end="   ")
    print()

if __name__ == "__main__":
    main()
