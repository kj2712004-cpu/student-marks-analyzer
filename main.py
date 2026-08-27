import csv
import os

name = input("Enter student full name: ")

subjects = ["Python", "Database", "Maths", "English", "Computer"]
marks = []

for subject in subjects:
    mark = float(input(f"Enter marks for {subject}: "))
    marks.append(mark)

total = sum(marks)
average = total / len(marks)

# Grade calculation
if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "B+"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

# Result calculation
result = "PASS" if average >= 40 else "FAIL"

# CGPA calculation
cgpa = average / 10

# Display result
print(f"\nStudent Name : {name}")
print(f"Total Marks  : {total}")
print(f"Average      : {average:.2f}")
print(f"Grade        : {grade}")
print(f"CGPA         : {cgpa:.2f}")
print(f"Result       : {result}")

# Save results to CSV file
file_name = "student_results.csv"
file_exists = os.path.exists(file_name)

with open(file_name, mode="a", newline="") as file:
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow([
            "StudentName",
            "Total Marks",
            "Average",
            "Grade",
            "CGPA",
            "Result"
        ])

    writer.writerow([
        name,
        total,
        average,
        grade,
        cgpa,
        result
    ])

print("\nStudent results saved to student_results.csv")