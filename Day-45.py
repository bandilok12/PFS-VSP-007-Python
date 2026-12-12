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
'''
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








