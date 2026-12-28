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



def update_student():
    students = read_students()
    sid = input("Enter Student ID: ")
    for s in students:
        if s["ID"] == sid:
            s["Name"] = input("Enter New Name: ")
            s["Semester"] = input("Enter New Semester: ")
            s["Department"] = input("Enter New Department: ")
            save_students(students)
            print("Student updated successfully!")
            return
    print("Student not found!")    


def delete_student():
    students = read_students()
    sid = input("Enter Student ID: ")
    updated = [s for s in students if s["ID"] != sid]
    if len(updated) == len(students):
        print("Student not found!")
        return
    save_students(updated)
    print("Student deleted successfully!")    



def main():
    actions = {"1": add_student, "2": display_students, "3": search_student,
               "4": update_student, "5": delete_student}
    while True:
        print("\n===== STUDENT MANAGEMENT =====")
        print("1. Add Student\n2. Display Students\n3. Search Student")
        print("4. Update Student\n5. Delete Student\n6. Exit")
        choice = input("Enter choice: ")
        if choice == "6":
            break
        if choice in actions:
            actions[choice]()
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()    