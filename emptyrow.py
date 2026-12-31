import csv

try:
    with open("students.csv", "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if not row:
                print("Warning: Empty row found!")
                continue

            print(row)

except FileNotFoundError:
    print("File not found!")