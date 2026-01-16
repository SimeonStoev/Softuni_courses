command = input()
courses = {}

while command != "end":
    course_list = command.split(" : ")
    if course_list[0] not in courses:
        courses[course_list[0]] = {"students": []}
    if course_list[1] not in courses[course_list[0]]["students"]:
        courses[course_list[0]]["students"].append(course_list[1])

    command = input()

for key, value in courses.items():
    print(f"{key}: {len(value['students'])}")
    for student in value["students"]:
        print(f"-- {student}")
