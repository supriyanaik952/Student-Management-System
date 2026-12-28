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


def add_student():
    students = read_students()
    sid = input("Enter Student ID: ")
    for s in students:
        if s["ID"] == sid:
            print("Student ID already exists!")
            return
    name = input("Enter Student Name: ")
    sem = input("Enter Semester: ")
    dept = input("Enter Department: ")
    students.append({"ID": sid, "Name": name, "Semester": sem, "Department": dept})
    save_students(students)
    print("Student added successfully!")        



def display_students():
    students = read_students()
    if not students:
        print("No student records found!")
        return
    for s in students:
        print(s)    


def search_student():
    sid = input("Enter Student ID: ")
    for s in read_students():
        if s["ID"] == sid:
            print("Student Found!")
            print(s)
            return
    print("Student not found!")        