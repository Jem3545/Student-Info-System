import json
import os
from src.models.student import Student

class StudentService:
    def __init__(self, json_path='data/students.json'):
        self.json_path = json_path
        self.students = self.load_students()

    def load_students(self):
        if os.path.exists(self.json_path):
            with open(self.json_path, 'r') as f:
                try:
                    data = json.load(f)
                    return [Student.from_dict(d) for d in data]
                except json.JSONDecodeError:
                    return []
        return []

    def save_students(self):
        with open(self.json_path, 'w') as f:
            json.dump([s.to_dict() for s in self.students], f, indent=4)

    def add_student(self, student):
        self.students.append(student)
        self.save_students()

    def get_all_students(self):
        return self.students

    def find_student_by_id(self, student_id):
        for s in self.students:
            if s.id == student_id:
                return s
        return None

    def update_student(self, student_id, name=None, age=None, program=None, address=None, email=None, contact_number=None):
        student = self.find_student_by_id(student_id)
        if student:
            if name is not None:
                student.name = name
            if age is not None:
                student.age = age
            if program is not None:
                student.program = program
            if address is not None:
                student.address = address
            if email is not None:
                student.email = email
            if contact_number is not None:
                student.contact_number = contact_number
            self.save_students()
            return True
        return False

    def delete_student(self, student_id):
        initial_count = len(self.students)
        self.students = [s for s in self.students if s.id != student_id]
        if len(self.students) != initial_count:
            self.save_students()
            return True
        return False
