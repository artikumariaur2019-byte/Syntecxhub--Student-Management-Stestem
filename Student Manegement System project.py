import json

class Student:
    def __init__(self, sid, name, grade):
        self.sid = sid
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.sid,
            "name": self.name,
            "grade": self.grade
        }


class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = []
        self.load_data()

    def load_data(self):
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
                for s in data:
                    self.students.append(
                        Student(s["id"], s["name"], s["grade"])
                    )
        except:
           self.students = []

    def save_data(self):
        with open(self.filename, "w") as f:
            json.dump([s.to_dict() for s in self.students], f, indent=4)

    def add_student(self, sid, name, grade):
        for s in self.students:
            if s.sid == sid:
                print("Student ID already exists!")
                return
        self.students.append(Student(sid, name, grade))
        self.save_data()
        print("Student added successfully")

    def update_student(self, sid, name, grade):
        for s in self.students:
            if s.sid == sid:
                s.name = name
                s.grade = grade
                self.save_data()
                print("Student updated")
                return
        print("Student not found")

    def delete_student(self, sid):
        for s in self.students:
            if s.sid == sid:
                self.students.remove(s)
                self.save_data()
                print("Student deleted")
                return
        print("Student not found")

    def list_students(self):
        if not self.students:
            print("No records found")
            return

        print("\nID\tName\t\tGrade")
        print("-" * 30)
        for s in self.students:
            print(f"{s.sid}\t{s.name}\t\t{s.grade}")


manager = StudentManager()

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Update Student")
    print("3. Delete Student")
    print("4. List Students")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        sid = input("Enter ID: ")
        name = input("Enter Name: ")
        grade = input("Enter Grade: ")
        manager.add_student(sid, name, grade)

    elif choice == "2":
        sid = input("Enter ID to update: ")
        name = input("Enter New Name: ")
        grade = input("Enter New Grade: ")
        manager.update_student(sid, name, grade)

    elif choice == "3":
        sid = input("Enter ID to delete: ")
        manager.delete_student(sid)

    elif choice == "4":
        manager.list_students()

    elif choice == "5":
        print("Exiting program")
        break

    else:
        print("Invalid choice")















