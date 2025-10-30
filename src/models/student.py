class Student:
    def __init__(self, student_id, name, age, program, address, email, contact_number):
        self.id = student_id
        self.name = name
        self.age = age
        self.program = program
        self.address = address
        self.email = email
        self.contact_number = contact_number

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "program": self.program,
            "address": self.address,
            "email": self.email,
            "contact_number": self.contact_number
        }

    @staticmethod
    def from_dict(data):
        return Student(
            data['id'],
            data['name'],
            data['age'],
            data['program'],
            data.get('address',''),
            data.get('email',''),
            data.get('contact_number','')
        )
