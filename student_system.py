import re

# ============================================================================
# PART 1 — REGULAR EXPRESSION TASKS
# ============================================================================

# Task 1: Extract Student Data Using Regex
def extract_student_data(raw_data):
    pattern = r"ID:\s*(?P<id>\d{4}-\d{3})\s*\|\s*Name:\s*(?P<name>[A-Za-z\s]+)\s*\|\s*Email:\s*(?P<email>[\w\.\-]+@[\w\.\-]+\.\w+)\s*\|\s*Age:\s*(?P<age>\d+)"
    match = re.search(pattern, raw_data)
    if match:
        return {'id': match.group('id'), 'name': match.group('name').strip(), 
                'email': match.group('email'), 'age': int(match.group('age'))}
    return None

# Task 2: Validate Email Format
def validate_email(email):
    email_pattern = r'^[a-zA-Z0-9][a-zA-Z0-9\.\-\_]*@[a-zA-Z0-9\-]+\.[a-zA-Z]{2,}$'
    return bool(re.fullmatch(email_pattern, email))

# Task 3: Replace Sensitive Info
def mask_email(email):
    return re.sub(r'^[\w\.\-]+(?=@)', '*****', email)

# Task 4: Find All Words in a Name
def find_name_words(name):
    return re.findall(r'[A-Za-z]+', name)

def validate_id(student_id):
    return bool(re.match(r'^\d{4}-\d{3}$', student_id))

def validate_name(name):
    return bool(re.match(r'^[A-Za-z\s]+$', name))

# ============================================================================
# PART 2 — PYTHON OOP TASKS
# ============================================================================

# Task 5 & 6: Create Student Class with Encapsulation
class Student:
    def __init__(self, student_id, name, email, age):
        self.student_id = student_id
        self.name = name
        self.__email = email
        self.__age = age
    
    def get_email(self):
        return self.__email
    
    def set_email(self, email):
        if validate_email(email):
            self.__email = email
        else:
            raise ValueError(f"Invalid email format: {email}")
    
    def get_age(self):
        return self.__age
    
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            raise ValueError("Age must be a positive number")
    
    def display_info(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.__email}")
        print(f"Age: {self.__age}")

# Task 8: Inheritance
class Scholar(Student):
    def __init__(self, student_id, name, email, age, scholarship_type):
        super().__init__(student_id, name, email, age)
        self.scholarship_type = scholarship_type
    
    def display_scholar_info(self):
        self.display_info()
        print(f"Scholarship: {self.scholarship_type}")

# ============================================================================
# PART 3 — INTEGRATION TASK
# ============================================================================

# Task 7: Multiple Objects & Task 9: Full System Integration
def main():
    students_raw = [
        "ID: 2025-001 | Name: Juan Dela Cruz | Email: juan.cruz@example.com | Age: 20",
        "ID: 2025-002 | Name: Maria Santos | Email: maria.santos@school.edu | Age: 21"
    ]
    
    scholarship_ids = {"2025-002": "Academic"}
    student_records = []
    
    for raw_data in students_raw:
        extracted = extract_student_data(raw_data)
        if extracted and validate_id(extracted['id']) and validate_name(extracted['name']) and validate_email(extracted['email']):
            if extracted['id'] in scholarship_ids:
                student = Scholar(extracted['id'], extracted['name'], extracted['email'], 
                                  extracted['age'], scholarship_ids[extracted['id']])
            else:
                student = Student(extracted['id'], extracted['name'], extracted['email'], extracted['age'])
            student_records.append(student)
    
    for i, student in enumerate(student_records):
        if isinstance(student, Scholar):
            student.display_scholar_info()
        else:
            student.display_info()
        if i < len(student_records) - 1:
            print("-" * 25)

if __name__ == "__main__":
    main()
