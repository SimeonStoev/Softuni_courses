command = input()
students = []

while ":" in command:
    student = command.split(":")
    student_single = {"name": student[0], "ID": int(student[1]), "course": student[2]}
    students.append(student_single)
    command = input()

course_name = command.replace("_", " ")
for student in students:
    if student["course"] == course_name:
        print(f"{student['name']} - {student['ID']}")