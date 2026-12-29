# Store 15 students using dictionaries
students = [
    {"roll_no": 1, "name": "Rahul", "course": "Btech"},
    {"roll_no": 2, "name": "Priya", "course": "BBA"},
    {"roll_no": 3, "name": "Amit", "course": "BCA"},
    {"roll_no": 4, "name": "Sneha", "course": "Btech"},
    {"roll_no": 5, "name": "Rohit", "course": "BBA"},
    {"roll_no": 6, "name": "Neha", "course": "BCA"},
    {"roll_no": 7, "name": "Karan", "course": "Btech"},
    {"roll_no": 8, "name": "Pooja", "course": "BBA"},
    {"roll_no": 9, "name": "Vikas", "course": "BCA"},
    {"roll_no": 10, "name": "Anjali", "course": "Btech"},
    {"roll_no": 11, "name": "Sahil", "course": "BBA"},
    {"roll_no": 12, "name": "Riya", "course": "BCA"},
    {"roll_no": 13, "name": "Akash", "course": "Btech"},
    {"roll_no": 14, "name": "Meena", "course": "BBA"},
    {"roll_no": 15, "name": "Arjun", "course": "Btech"}
]

# Find students by course
search_course = input("Enter course name: ")

print("\nStudents in", search_course, ":")

for student in students:
    if student["course"].lower() == search_course.lower():
        print(student["name"], "-", student["roll_no"])

# Count students in each course
course_count = {}

for student in students:
    course = student["course"]

    if course in course_count:
        course_count[course] += 1
    else:
        course_count[course] = 1

print("\nCourse-wise student count:")

for course, count in course_count.items():
    print(course, ":", count)
