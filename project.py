"""
Student Result Management System
Project I Developed using Python OOP Concepts
"""

import json
import os
from datetime import date

# ===================== CLASS DEFINITIONS =====================

class Subject:
    """Represents a subject with name and marks"""
    def __init__(self, name, full_marks, pass_marks, obtained_marks):
        self.name = name
        self.full_marks = full_marks
        self.pass_marks = pass_marks
        self.obtained_marks = obtained_marks

    def is_passed(self):
        return self.obtained_marks >= self.pass_marks

    def to_dict(self):
        return {
            "name": self.name,
            "full_marks": self.full_marks,
            "pass_marks": self.pass_marks,
            "obtained_marks": self.obtained_marks
        }

    @staticmethod
    def from_dict(data):
        return Subject(data["name"], data["full_marks"], data["pass_marks"], data["obtained_marks"])


class Student:
    """Represents a student with personal info and subjects"""
    def __init__(self, roll_no, name, faculty, semester):
        self.roll_no = roll_no
        self.name = name
        self.faculty = faculty
        self.semester = semester
        self.subjects = []

    def add_subject(self, subject):
        self.subjects.append(subject)

    def get_total_marks(self):
        return sum(s.obtained_marks for s in self.subjects)

    def get_full_marks(self):
        return sum(s.full_marks for s in self.subjects)

    def get_percentage(self):
        if self.get_full_marks() == 0:
            return 0
        return (self.get_total_marks() / self.get_full_marks()) * 100

    def get_grade(self):
        pct = self.get_percentage()
        if pct >= 90: return "A+"
        elif pct >= 80: return "A"
        elif pct >= 70: return "B+"
        elif pct >= 60: return "B"
        elif pct >= 50: return "C+"
        elif pct >= 40: return "C"
        else: return "F"

    def has_passed(self):
        return all(s.is_passed() for s in self.subjects)

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "faculty": self.faculty,
            "semester": self.semester,
            "subjects": [s.to_dict() for s in self.subjects]
        }

    @staticmethod
    def from_dict(data):
        student = Student(data["roll_no"], data["name"], data["faculty"], data["semester"])
        for s in data.get("subjects", []):
            student.add_subject(Subject.from_dict(s))
        return student


class ResultManagementSystem:
    """Main system to manage all students and results"""
    DATA_FILE = "students_data.json"

    def __init__(self):
        self.students = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(self.DATA_FILE):
            try:
                with open(self.DATA_FILE, "r") as f:
                    data = json.load(f)
                    for roll, sdata in data.items():
                        self.students[roll] = Student.from_dict(sdata)
                print("  [Data loaded successfully]")
            except:
                self.students = {}

    def save_data(self):
        with open(self.DATA_FILE, "w") as f:
            json.dump({roll: s.to_dict() for roll, s in self.students.items()}, f, indent=2)

    def add_student(self):
        print("\n--- ADD NEW STUDENT ---")
        roll = input("Enter Roll No: ").strip()
        if roll in self.students:
            print("  Student with this Roll No already exists!")
            return

        name = input("Enter Student Name: ").strip()
        faculty = input("Enter Faculty (e.g. BCA, BIT): ").strip()
        semester = input("Enter Semester: ").strip()

        student = Student(roll, name, faculty, semester)

        print("\nEnter Subjects (type 'done' when finished):")
        while True:
            sub_name = input("  Subject Name (or 'done'): ").strip()
            if sub_name.lower() == 'done':
                break
            try:
                full = int(input(f"  Full Marks for {sub_name}: "))
                pass_m = int(input(f"  Pass Marks for {sub_name}: "))
                obtained = int(input(f"  Obtained Marks for {sub_name}: "))
                if obtained > full:
                    print("  Obtained marks cannot exceed full marks! Try again.")
                    continue
                student.add_subject(Subject(sub_name, full, pass_m, obtained))
                print(f"  ✓ {sub_name} added.")
            except ValueError:
                print("  Invalid marks! Please enter numbers.")

        self.students[roll] = student
        self.save_data()
        print(f"\n✓ Student '{name}' added successfully!")

    def view_result(self):
        print("\n--- VIEW STUDENT RESULT ---")
        roll = input("Enter Roll No: ").strip()
        if roll not in self.students:
            print("  Student not found!")
            return
        self.print_result(self.students[roll])

    def print_result(self, student):
        print("\n" + "="*55)
        print("        STUDENT RESULT MANAGEMENT SYSTEM")
        print("="*55)
        print(f"  Name      : {student.name}")
        print(f"  Roll No   : {student.roll_no}")
        print(f"  Faculty   : {student.faculty}")
        print(f"  Semester  : {student.semester}")
        print(f"  Date      : {date.today()}")
        print("-"*55)
        print(f"  {'Subject':<20} {'Full':>6} {'Pass':>6} {'Obtain':>8} {'Status':>8}")
        print("-"*55)
        for s in student.subjects:
            status = "PASS" if s.is_passed() else "FAIL"
            print(f"  {s.name:<20} {s.full_marks:>6} {s.pass_marks:>6} {s.obtained_marks:>8} {status:>8}")
        print("-"*55)
        print(f"  {'TOTAL':<20} {student.get_full_marks():>6} {'':>6} {student.get_total_marks():>8}")
        print(f"  Percentage : {student.get_percentage():.2f}%")
        print(f"  Grade      : {student.get_grade()}")
        print(f"  Result     : {'PASSED ✓' if student.has_passed() else 'FAILED ✗'}")
        print("="*55)

    def view_all_students(self):
        if not self.students:
            print("\n  No students found!")
            return
        print("\n--- ALL STUDENTS ---")
        print(f"  {'Roll No':<10} {'Name':<20} {'Faculty':<10} {'Semester':<8} {'%':>7} {'Grade':>6} {'Result':>8}")
        print("-"*70)
        for roll, s in self.students.items():
            result = "PASS" if s.has_passed() else "FAIL"
            print(f"  {roll:<10} {s.name:<20} {s.faculty:<10} {s.semester:<8} {s.get_percentage():>6.1f}% {s.get_grade():>6} {result:>8}")

    def update_marks(self):
        print("\n--- UPDATE STUDENT MARKS ---")
        roll = input("Enter Roll No: ").strip()
        if roll not in self.students:
            print("  Student not found!")
            return
        student = self.students[roll]
        print(f"  Student: {student.name}")
        for i, s in enumerate(student.subjects):
            print(f"  {i+1}. {s.name} (Current: {s.obtained_marks})")
        try:
            choice = int(input("  Select subject number to update: ")) - 1
            if 0 <= choice < len(student.subjects):
                new_marks = int(input(f"  New marks for {student.subjects[choice].name}: "))
                if new_marks > student.subjects[choice].full_marks:
                    print("  Marks exceed full marks!")
                    return
                student.subjects[choice].obtained_marks = new_marks
                self.save_data()
                print("  ✓ Marks updated successfully!")
            else:
                print("  Invalid choice!")
        except ValueError:
            print("  Invalid input!")

    def delete_student(self):
        print("\n--- DELETE STUDENT ---")
        roll = input("Enter Roll No: ").strip()
        if roll not in self.students:
            print("  Student not found!")
            return
        confirm = input(f"  Delete '{self.students[roll].name}'? (yes/no): ")
        if confirm.lower() == 'yes':
            del self.students[roll]
            self.save_data()
            print("  ✓ Student deleted.")

    def search_student(self):
        print("\n--- SEARCH STUDENT ---")
        query = input("Enter Name or Roll No: ").strip().lower()
        found = False
        for roll, s in self.students.items():
            if query in s.name.lower() or query in roll.lower():
                self.print_result(s)
                found = True
        if not found:
            print("  No matching student found!")

    def class_statistics(self):
        if not self.students:
            print("\n  No data available!")
            return
        total = len(self.students)
        passed = sum(1 for s in self.students.values() if s.has_passed())
        failed = total - passed
        avg_pct = sum(s.get_percentage() for s in self.students.values()) / total
        top = max(self.students.values(), key=lambda s: s.get_percentage())

        print("\n--- CLASS STATISTICS ---")
        print(f"  Total Students : {total}")
        print(f"  Passed         : {passed}")
        print(f"  Failed         : {failed}")
        print(f"  Pass Rate      : {(passed/total)*100:.1f}%")
        print(f"  Class Average  : {avg_pct:.2f}%")
        print(f"  Top Student    : {top.name} ({top.get_percentage():.1f}%)")


# ===================== MAIN MENU =====================

def main():
    system = ResultManagementSystem()

    while True:
        print("\n" + "="*45)
        print("    STUDENT RESULT MANAGEMENT SYSTEM")
        print("="*45)
        print("  1. Add New Student")
        print("  2. View Student Result")
        print("  3. View All Students")
        print("  4. Update Student Marks")
        print("  5. Search Student")
        print("  6. Class Statistics")
        print("  7. Delete Student")
        print("  0. Exit")
        print("="*45)

        choice = input("  Enter your choice: ").strip()

        if choice == '1':
            system.add_student()
        elif choice == '2':
            system.view_result()
        elif choice == '3':
            system.view_all_students()
        elif choice == '4':
            system.update_marks()
        elif choice == '5':
            system.search_student()
        elif choice == '6':
            system.class_statistics()
        elif choice == '7':
            system.delete_student()
        elif choice == '0':
            print("\n  Thank you! Goodbye.\n")
            break
        else:
            print("  Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
