#Hierarchical Inheritance
'''
class Account:
    """Base Account"""
    def __init__(self,name,phone):
        self.name = name
        self.phone = phone
    def send_otp(self,code):
        print(f'OTP {code} sent to {self.name} - {self.phone}')
class Customer(Account):
    """Buyer Account"""
    def place_order(self,item,amount):
        print(f'{self.name} ordered {item} for Rs.{amount}')
class DeliveryPartner(Account):
    """Rider Account"""
    def mark_delivered(self,order_id):
        print(f'{self.name} delivered order {order_id}')
    
customer = Customer("Ganesh","9876454346")
customer.send_otp(4567)
customer.place_order("Puri",40)
partner = DeliveryPartner("Rajesh","7834928483")
partner.send_otp(7654)
partner.mark_delivered("134")
'''
#Hybrid Inheritance

class Person:
    """Profile shared by everyone"""
    def __init__(self,name):
        self.name = name
class Student(Person):
    """Role that attends classes"""
    def attend_class(self,subject):
        return f'{self.name} attended {subject}'
class Staff(Person):
    """Role that grades lab work"""
    def grade_lab(self,lab_name):
        return f'{self.name} graded {lab_name}'
class TeachingAssistant(Student,Staff):
    """Combining student study and staff grading"""
    def daily(self,subject,lab_name):
        return f'{self.attend_class(subject)} | {self.grade_lab(lab_name)}'
t = TeachingAssistant("Praneeth")
print(t.daily("Python","Lab-2"))
