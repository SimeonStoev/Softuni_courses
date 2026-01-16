n = int(input())
students = {}

for i in range(n):
    student_name = input()
    student_grade = float(input())

    if student_name not in students:
        students[student_name] = []
    students[student_name].append(student_grade)

for student, grades in students.items():
    if sum(grades) / len(grades) >= 4.50:
        print(f"{student} -> {sum(grades) / len(grades):.2f}")
