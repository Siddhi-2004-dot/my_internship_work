
students = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 76,
    "Sneha": 95,
    "Rohan": 68
}

# Function to calculate average
def average():
    total = sum(students.values())
    avg = total / len(students)
    print("Average marks:", avg)
# Function to find topper
def topper():
    name = max(students, key=students.get)
    print("Topper:", name)
    print("Highest marks:", students[name])
# Function to search student
def search(name):
    if name in students:
        print("Student found:", name)
        print("Marks:", students[name])
    else:
        print("Student not found")
# Function to sort students
def sort():
    sorted_students = sorted(
        students.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("Students sorted by marks:")
    for name, marks in sorted_students:
        print(name, ":", marks)


# Main program
while True:
    print("\n--- Student Management System ---")
    print("1. Average")
    print("2. Topper")
    print("3. Search Student")
    print("4. Sort Students")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        average()

    elif choice == 2:
        topper()

    elif choice == 3:
        name = input("Enter student name: ")
        search(name)

    elif choice == 4:
        sort()

    elif choice == 5:
        print("Program ended")
        break

    else:
        print("Invalid choice")
