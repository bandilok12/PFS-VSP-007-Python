'''
University Management System using OOP
--> It allows administrators to manage students,courses and faculty members.
The System should allow students to enroll in courses,view their course schedules
and check their grades...Faculty members should be able to view their course assignments
and student roasters...
'''
#Define the classes
class University:
    num_universities = 0  #class variable
    def __init__(self,name):
        self.name = name
        self.departments = []
        University.num_universities += 1  #increment class variable
    #Instance method
    def add_department(self,department):
        self.departments.append(department)
    @classmethod
    def get_num_universities(cls):
        return cls.num_universities
#univ = University("Andhra University")
#univ.add_department("CSE")
#print(univ.name,univ.departments)
class Department:
    def __init__(self,name,university):
        self.name = name
        self.university = university
        self.courses = []
    def add_course(self,course):
        self.courses.append(course)
    @staticmethod
    def get_department_type():
        return "Academic Department"
class Course:
    def __init__(self,course_id,name,credits):
        self.course_id = course_id
        self.name = name
        self.credits = credits
        self.students = []  #we can update students
        self.schedule = {}
    def add_student(self,student):
        self.students.append(student)
    def set_schedule(self,schedule):
        self.schedule = schedule
#Let us create remaining classes Faculty and Students
class Student:
    def __init__(self,student_id,name,major):
        self.student_id = student_id
        self.name = name
        self.major = major
        self.courses = []
    def enroll(self,course):
        self.courses.append(course)
    def view_schedule(self):
        print("Course Schedule")
        for course in self.courses:
            print(f'{course.name} ({course.course_id}):{course.credits} credits')
            for day,time in course.schedule.items():
                print(f'{day}:{time}')
            print()
class UndergraduateStudent(Student):
    def __init__(self,student_id,name,major,gpa):
        super().__init__(student_id,name,major)
        self.gpa = gpa
    def view_schedule(self):
        super().view_schedule()
class Faculty:
    def __init__(self,faculty_id,name,department):
        self.faculty_id = faculty_id
        self.name = name
        self.department = department
        self.courses = []
    def assign_course(self,course):
        self.courses.append(course)
    def view_roaster(self):
        print("Student Roaster:",end="")
        for course in self.courses:
            print(f'{course.name} ({course.course_id})')
            for student in course.students:
                print(f'{student.name} ({student.student_id})')
            print()
    @classmethod
    def get_faculty_type(cls):
        return "Academic Faculty"
#Create objects
university = University("Codegnan University")
department = Department("PFS-VSP-007",university)
course1 = Course("CGVI0101","Python",10)
course2 = Course("CGVI0102","Aptitude",5)
course3 = Course("CGVI0103","Frontend",10)
course1.set_schedule({"Monday":"9:00AM - 11:00AM","Wednesday":"2:00PM - 4:00PM"})
course2.set_schedule({"Tuesday":"10:00AM - 12:00AM","Thursday":"1:00PM - 3:00PM"})
course3.set_schedule({"Friday":"9:00AM - 11:00AM","Saturday":"2:00PM - 4:00PM"})

student1 = UndergraduateStudent("CGVI0519","Kaushik","Computer Science",6.5)
student2 = UndergraduateStudent("CGVI0527","Vijay","Computer Science",7.9)
student3 = UndergraduateStudent("CGVI0241","Bala","Computer Science",7.5)
faculty1 = Faculty("CGTD0001","Saketh",department)
faculty2 = Faculty("CGTD0101","Yogitha",department)
faculty3 = Faculty("CGTD0045","Mallikharjun",department)
#Perform Operations
student1.enroll(course2)
student2.enroll(course3)
student3.enroll(course1)
faculty1.assign_course(course1)
faculty2.assign_course(course2)
faculty3.assign_course(course3)
faculty1.view_roaster()
faculty2.view_roaster()
faculty3.view_roaster()
university.add_department(department)
department.add_course(course1)
department.add_course(course2)
department.add_course(course3)
print("----> Welcome to University Management System ---->")
print("Number of Universities:",University.get_num_universities())
print("Department Type:",Department.get_department_type())
print("Faculty Type:",Faculty.get_faculty_type())
student1.view_schedule()
student2.view_schedule()
student3.view_schedule()
