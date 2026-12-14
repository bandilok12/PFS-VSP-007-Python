'''
Inheritance --> It is one of the key features of OOP.It allows the properties of
acquisition from one class to another class
base class(Parent class) and derived class(child class)..
Properties(attributes and methods)

Inheritance promotes --> Code Reusability,Maintainability,better organization..

Syntax:
class BaseClass:
    .......
    statement(s)...
    .......
class DerivedClass(BaseClass):
    .......
    statement(s)...

#Scenario of user name updating in the portal..

class Users:   #base class
    """User details"""
    def __init__(self,fname,lname):
        self.fname = fname
        self.lname = lname
    def full_name(self):
        return self.fname + self.lname
#user1 = Users("lokesh","bandi")
#print(user1.full_name())
#print(user1.__dict__)

class UpdateUsers(Users):   #Derived class (child class)
    #pass
    def update_name(self):
        return (self.fname.strip()+" "+self.lname.strip()).title()
    
user2 = UpdateUsers("lokesh","bandi")
print(user2.full_name())  #base class method
#print(dir(user2))
print(user2.update_name())  #child class method
'''
#Single Inheritance --> It occurs when one child class inherits
#the properties from one parent class --> Fingerprint
'''
Syntax:
class parent:
    pass
class child(parent):
    pass

#Banking Scenario

class RBI:
    """Parent class with major cash holding"""
    available_cash = 10000000  #class attribute
    @classmethod
    def rbi_cash(cls):
        print(f'RBI has {cls.available_cash}')
class SBI(RBI):
    pass
class HDFC(RBI):
    hdfc_cash = 5000000
    @classmethod
    def hd_cash(cls):
        print(f'HDFC Cash is {cls.hdfc_cash}')
        print(f'Total cash is {cls.hdfc_cash + cls.available_cash}')
#sbi_accnt = SBI()
#print(dir(sbi_accnt))
#print(sbi_accnt.available_cash)
#sbi_accnt.rbi_cash()
hdfc = HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()


class RBI:
    """Parent class with major cash holding"""
    cash = 10000000  #class attribute
    @classmethod
    def rbi_cash(cls):
        print(f'RBI has {RBI.cash}')
class SBI(RBI):
    pass
class HDFC(RBI):
    cash = 5000000
    @classmethod
    def hd_cash(cls):
        print(f'HDFC Cash is {cls.cash}')
        #print(f'Total cash is {cls.cash + cls.cash}')
        print(f'Total cash is {cls.cash + RBI.cash}')
hdfc = HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()
print(RBI.cash)
print(HDFC.cash)


#Now let us implement the same using Constructor
#Kid --> Father Scenario

class Father:
    """Father class will have some property value"""
    def __init__(self):
        self.property = 5000000
    def father_property(self):
        print(f'Father property is {self.property}')
class Kid(Father):
    pass
k = Kid()
print(k.property)
k.father_property()

#now we extend same example
class Father:
    """Father class will have some property value"""
    def __init__(self):
        self.property = 5000000
    def father_property(self):
        print(f'Father property is {self.property}')
class Kid(Father):
    def __init__(self):
        self.property = 100000
    def kid_property(self):
        print(f'Kid own property is {self.property}')
        print(f'Kid final property is {self.property + self.property}')
        #print(f'Kid final property is {self.property + Father.property}')
k = Kid()
k.kid_property()
k.father_property()  #Constructor overriding is happening

In above case Parent class constructor is overridden so now we have the
usage of super() --> Constructor Overriding
-->super().__init__() --> calls superclass constructor
-->super().__init__(args) --> calls superclass constructor with args
-->super().method() --> calls superclass method..

class Father:
    """Father class will have some property value"""
    def __init__(self):
        self.property1 = 5000000
    def father_property(self):
        print(f'Father property is {self.property1}')
class Kid(Father):
    def __init__(self):
        super().__init__()  #calling superclass constructor
        self.property = 100000
    def kid_property(self):
        print(f'Kid own property is {self.property}')
        print(f'Kid final property is {self.property + self.property1}')
k = Kid()
k.kid_property()
k.father_property() 


#Calling Superclass constructor with arguments
class Father:
    """Father class will have some property value"""
    def __init__(self,fproperty):
        self.fproperty = fproperty
    def father_property(self):
        print(f'Father property is {self.fproperty}')
class Kid(Father):
    def __init__(self,kproperty,fproperty):
        super().__init__(fproperty)  #calling superclass constructor with attributes
        self.kproperty = kproperty
        #super().__init__(fproperty)
    def kid_property(self):
        print(f'Kid own property is {self.kproperty}')
        print(f'Kid final property is {self.kproperty + self.fproperty}')
#val = Kid(500000)
#val.kid_property()
#g = Father(650000)
#g.father_property()
data = Kid(500000,1000000)
data.kid_property()
data.father_property()

#Now let us understand --> Method Overriding --> what if parent class and
#child has same instance method names,now it overrides so it avoid
#we can either change the method name or use super().method()

#Area Calculation scenarios

class Square:
    """Square Area Calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x = x #instance attributes
    #instance method
    def sq_area(self):
        print(f'Area of Square is {self.x * self.x}')
class Rectangle(Square):
    """Rectangle is childclass"""
    def __init__(self,x,y):
        super().__init__(x)  #calling superclass constructor
        self.y = y
    def r_area(self):
        print(f'Area of Rectangle is {self.x * self.y}')
cal = Rectangle(7,5)
print(dir(cal))
cal.r_area()
cal.sq_area()

#now in above case make method names as same..
class Square:
    """Square Area Calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x = x #instance attributes
    #instance method
    def area(self):
        print(f'Area of Square is {self.x * self.x}')
class Rectangle(Square):
    """Rectangle is childclass"""
    def __init__(self,x,y):
        super().__init__(x)  #calling superclass constructor
        self.y = y
    def area(self):
        super().area()  #calling superclass method
        print(f'Area of Rectangle is {self.x * self.y}')
#f = Rectangle(7,8)
#f.area()  #in this case parent class method is overriden so we use super()
#f.area()
x,y = map(float,input("Enter the values:").split(','))
result = Rectangle(x,y)
result.area()
'''
#Multiple Inheritance --> One child class acquiring properties from
#multiple parent classes... -->Child (Genes) --> Mother,Father
'''
class Baseclass1:
    pass
class Baseclass2:
    pass
class Baseclass3(Baseclass1,Baseclass2):
    pass

#WhatsApp Scenario

class Users:
    """Users with simple feature"""
    def send_message(self):
        print("Sending Message")

class Notifications:
    """User sending notifications"""
    def notification(self):
        print("Notification Sent")

class PremiumUsers(Users,Notifications):
    """Premium User"""
    def premium(self):
        print("Accessing Premium Features")
u1 = PremiumUsers()
u1.send_message()
u1.notification()
u1.premium()
'''
#Multilevel --> One class acquires properties from another class
#in level by level
'''
class GrandParent:
    pass
class Parent(GrandParent):
    pass
class Child(Parent):
    pass
'''
class Users:
    def make_calls(self):
        print("Making video calls")
class BusinessUsers(Users):
    def create_catalog(self):
        print("Display Catalog")
class VerifiedBusinessUsers(BusinessUsers):
    def verification_badge(self):
        print("Blue Tick verified")
user1 = VerifiedBusinessUsers()
user1.make_calls()
user1.create_catalog()
user1.verification_badge()
user2 = BusinessUsers()
user2.create_catalog()
user2.make_calls()



        
