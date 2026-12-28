import csv

FILE = "students.csv"
FIELDS = ["ID", "Name", "Semester", "Department"]

def read_students():
    with open(FILE, newline="") as f:
        return list(csv.DictReader(f))

def save_students(students):
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)