import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from src.models.student import Student
from src.services.student_service import StudentService
from src.utils.io_utils import get_input


def display_menu():
    print("\n--- Student Information System ---")
    print("1. Add new student")
    print("2. View all students")
    print("3. Update student information")
    print("4. Delete student")
    print("5. Exit")


def main():
    student_service = StudentService(json_path='data/students.json')
    while True:
        display_menu()
        choice = input("Enter choice: ").strip()
        if choice == '1':
            student_id = get_input("Enter Student ID: ")
            name = get_input("Enter Name: ")
            age = get_input("Enter Age: ", cast_func=int)
            program = get_input("Enter Program: ")
            address = get_input("Enter Address: ")
            email = get_input("Enter Email: ")
            contact_number = get_input("Enter Contact Number: ")
            student = Student(student_id, name, age, program, address, email, contact_number)
            student_service.add_student(student)
            print("Student added successfully.")
        elif choice == '2':
            students = student_service.get_all_students()
            if not students:
                print("No student records found.")
            else:
                print("\nStudent Records:")
                for s in students:
                    print(f"ID: {s.id}, Name: {s.name}, Age: {s.age}, Program: {s.program}, Address: {s.address}, Email: {s.email}, Contact Number: {s.contact_number}")
        elif choice == '3':
            student_id = get_input("Enter Student ID to update: ")
            student = student_service.find_student_by_id(student_id)
            if not student:
                print("Student not found!")
                continue
            name = get_input(f"Current Name [{student.name}]: ", optional=True, allow_empty=True) or student.name
            age_input = get_input(f"Current Age [{student.age}]: ", cast_func=int, optional=True, allow_empty=True)
            age = age_input if age_input is not None else student.age
            program = get_input(f"Current Program [{student.program}]: ", optional=True, allow_empty=True) or student.program
            address = get_input(f"Current Address [{student.address}]: ", optional=True, allow_empty=True) or student.address
            email = get_input(f"Current Email [{student.email}]: ", optional=True, allow_empty=True) or student.email
            contact_number = get_input(f"Current Contact Number [{student.contact_number}]: ", optional=True, allow_empty=True) or student.contact_number
            updated = student_service.update_student(student_id, name, age, program, address, email, contact_number)
            if updated:
                print("Student updated successfully.")
            else:
                print("Update failed.")
        elif choice == '4':
            student_id = get_input("Enter Student ID to delete: ")
            if student_service.delete_student(student_id):
                print("Student deleted successfully.")
            else:
                print("Student not found.")
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == '__main__':
    main()
