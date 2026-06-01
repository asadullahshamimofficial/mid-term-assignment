class StudentDatabase:
    student_list = []

    @classmethod
    def add_student(cls, student):
        cls.student_list.append(student)

    @classmethod
    def find_student(cls, student_id):
        for student in cls.student_list:
            if student.get_id() == student_id:
                return student
        return None

class Student:
    def __init__(self, student_id, name, department, is_enrolled):
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.__is_enrolled = is_enrolled

        StudentDatabase.add_student(self)

    def enroll_student(self):
        if self.__is_enrolled:
            print("Student already enrolled.")
        else:
            self.__is_enrolled = True

    def drop_student(self):
        if not self.__is_enrolled:
            print("Student is not enrolled.")
        else:
            self.__is_enrolled = False

    def view_student_info(self):
        print("ID:", self.__student_id)
        print("Name:", self.__name)
        print("Department:", self.__department)
        print("Enrolled:", self.__is_enrolled)
        print()

    def get_id(self):
        return self.__student_id


s1 = Student(101, "Asad", "CSE", True)
s2 = Student(102, "Rahim", "EEE", False)
s3 = Student(103, "Karim", "BBA", True)


while True:
    print("1. View All Students")
    print("2. Enroll Student")
    print("3. Drop Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        for student in StudentDatabase.student_list:
            student.view_student_info()

    elif choice == "2":
        student_id = int(input("Enter Student ID: "))
        student = StudentDatabase.find_student(student_id)

        if student:
            student.enroll_student()
        else:
            print("Invalid Student ID")

    elif choice == "3":
        student_id = int(input("Enter Student ID: "))
        student = StudentDatabase.find_student(student_id)

        if student:
            student.drop_student()
        else:
            print("Invalid Student ID")

    elif choice == "4":
        break

    else:
        print("Invalid Choice")
