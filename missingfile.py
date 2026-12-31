try:
    with open("students.csv", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("Error: Student file not found!")