import json
import os

# -------------------- Student Class --------------------
class Student:
    def __init__(self, student_id, name):
        self.id = student_id
        self.name = name
        self.subjects = {}  # {subject: marks}

    def add_subject(self, subject, marks):
        if marks < 0 or marks > 100:
            print("Invalid marks! Must be between 0 and 100.")
            return
        self.subjects[subject] = marks

    def calculate_average(self):
        if not self.subjects:
            return 0
        return sum(self.subjects.values()) / len(self.subjects)

    def get_grade(self):
        avg = self.calculate_average()
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 50:
            return "C"
        else:
            return "Fail"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "subjects": self.subjects
        }

    @staticmethod
    def from_dict(data):
        student = Student(data["id"], data["name"])
        student.subjects = data["subjects"]
        return student


# -------------------- Grade Manager --------------------
class GradeManager:
    def __init__(self):
        self.students = []
        self.next_id = 1

    def add_student(self, name):
        student = Student(self.next_id, name)
        self.students.append(student)
        self.next_id += 1
        print(f"Student added with ID: {student.id}")

    def find_student(self, student_id):
        for s in self.students:
            if s.id == student_id:
                return s
        return None

    def update_scores(self, student_id):
        student = self.find_student(student_id)
        if not student:
            print("Student not found!")
            return

        subject = input("Enter subject: ")
        try:
            marks = float(input("Enter marks: "))
            student.add_subject(subject, marks)
            print("Updated successfully.")
        except ValueError:
            print("Invalid input!")

    def view_report(self, student_id):
        student = self.find_student(student_id)
        if not student:
            print("Student not found!")
            return

        print(f"\n--- Report for {student.name} (ID: {student.id}) ---")
        for sub, marks in student.subjects.items():
            print(f"{sub}: {marks}")

        avg = student.calculate_average()
        grade = student.get_grade()

        print(f"Average: {avg:.2f}")
        print(f"Grade: {grade}")

    def delete_student(self, student_id):
        student = self.find_student(student_id)
        if student:
            self.students.remove(student)
            print("Student deleted.")
        else:
            print("Student not found!")

    def save_to_file(self, filename="grades.json"):
        data = [s.to_dict() for s in self.students]
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        print("Data saved.")

    def load_from_file(self, filename="grades.json"):
        if not os.path.exists(filename):
            print("No file found.")
            return

        with open(filename, "r") as f:
            data = json.load(f)

        self.students = [Student.from_dict(d) for d in data]

        # Fix next_id (important, beginners miss this)
        if self.students:
            self.next_id = max(s.id for s in self.students) + 1

        print("Data loaded.")


# -------------------- Main Menu --------------------
def main():
    manager = GradeManager()
    manager.load_from_file()

    while True:
        print("\n===== Student Report Card Manager =====")
        print("1. Add Student")
        print("2. Update Scores")
        print("3. View Report")
        print("4. Delete Student")
        print("5. Save")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            manager.add_student(name)

        elif choice == "2":
            try:
                sid = int(input("Enter student ID: "))
                manager.update_scores(sid)
            except ValueError:
                print("Invalid ID!")

        elif choice == "3":
            try:
                sid = int(input("Enter student ID: "))
                manager.view_report(sid)
            except ValueError:
                print("Invalid ID!")

        elif choice == "4":
            try:
                sid = int(input("Enter student ID: "))
                manager.delete_student(sid)
            except ValueError:
                print("Invalid ID!")

        elif choice == "5":
            manager.save_to_file()

        elif choice == "6":
            manager.save_to_file()
            print("Exiting...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()