'''
OOP --> Object Oriented Programming is a paradigm that organizes software design
around objects rather than functions and logic..
An object is an entity which consists of
-->Attributes(Data) --> Properties or characteristics of the object
-->Methods(behaviour) : Functions or actions that object can perform

OOP focuses on creating reusable,scalable,modular and maintainable code.

A class is a blueprint of an object

Features of OOP --> Encapsulation,Inheritance,Polymorphism and Abstraction.

Syntax:
class Class_Name:
    """Doc String"""
    attributes (variables)
    ............
    ............
    def fname(self): #behaviour    #self is the reference of the current object
        ..............
        ..............
obj = Class_Name()
'''
#Wooden chair --> chair as object,class (blueprint which includes complete dimensions),
#Carpenter --> User,Materials,Wood --> memory

#Ecommerce Platform --> Mobiles,laptops --> price,features,reviews
#We define methods --> features(),price(),reviews()

#E-Commerce products Class
'''
class Product:
    """Product class with attributes and methods"""
    name = "Laptop"     #Class Attributes
    price = 71545.45
    quantity = 10
    #Methods(Functions)
    def display(self):
        print(f'Product name is {self.name},price is {self.price} and Quantity is {self.quantity}')
#An object is an instance of a class
product1 = Product()
print(product1)
print(product1.name,product1.price,product1.quantity)
product1.display()
product2 = Product()
product2.display()  #result is same as we have taken class variables
#Modifying attributes
product2.name = "Iphone"
product2.price = 55000
product2.quantity = 2
product2.display()

class Product:
    """Usage of class with attributes"""
    platform = "Flipkart"   #class attribute
    def store_products(self,name,price):
        self.name = name
        self.price = price
    def display_products(self):
        print(f'Product Name is {self.name}')
        print(f'Product price is {self.price}')
mobiles = Product()
print(dir(mobiles))
print(mobiles.platform)
mobiles.store_products("Iphone",54000)
mobiles.display_products()
mobile2 = Product()
mobile2.store_products("Oneplus",50000)
mobile2.display_products()
print(mobiles.__dict__)
print(mobile2.__dict__)
#Take dynamic data from user
for i in range(5):
    name = input("Enter the Product name:")
    price = float(input("Enter the price:"))
    mobiles = Product()
    mobiles.store_products(name,price)
    mobiles.display_products()
    print(mobiles.__dict__)

#Understand the usage of the Constructor,different types of
#Methods  ---> Instance, Class and static Methods....

#Usage of Constructor
class Students:
    """Student Details of PFS--VSP--007"""
    batch = "PFS--VSP--007" #Class attribute
    def student_details(self,name,age,place):
        self.name = name
        self.age = age
        self.place = place
    def display_details(self):
        print(f"Student name is {self.name}")
        print(f"Student is from {self.place} and age is {self.age}")
#Create the Object
st1 = Students()
print(f'Students belongs to {st1.batch}')
st1.student_details("balu",24,"vizag")
print(st1.age,st1.place,st1.name)
st1.display_details()
st2=Students()
st2.student_details("bala",23,"hyd")
st2.display_details()
print(st1.__dict__)
print(st2.__dict__)

#A Constructor ---> is used to automatically initialize an objects's
#attributes and set up its initial State the moment it is created
#From the Class ---> we are gonna use by  __init_()
#To have running automatic setup tasks,reducing repetitive code...
class Students:
    """Student Details of PFS-VSP-007"""
    batch = "PFS-VSP-007" #Class attribute
    def  __init__(self,name,age,place):
        self.name = name
        self.age = age
        self.place = place
    def display_details(self):
        print(f"Student name is {self.name}")
        print(f"Student is from {self.place} and age is {self.age}")
#Create the Object
st1 = Students("Lokesh",22,"Vizag")
print(st1.name,st1.age,st1.batch)
st1.display_details()
st2 = Students("Vinay",25,"Hyd")
st2.display_details()

#Types of methods --> Instance Methods
#instance methods work with instance attributes (self)
#inside a class that operates on a specific object(instance of a class)
#All methods below constructor --> instance methods
#While (__init__()) --> sets up an object creation,instance
#methods define what that object can do afterwards

class BankAccount:
    """Understand the usage Instance methods"""
    def __init__(self,owner,balance):
        self.owner = owner  #Public attributes
        self.balance = balance
    #Instance methods
    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("Deposit cannot be negative")
        self.balance += amount
    def withdraw(self,amount):
        if amount <= 0:
            raise ValueError("Withdrawl must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient Funds")
        self.balance -= amount
    def summary(self):
        return f"{self.owner}:{self.balance}"
user1 = BankAccount("Lokesh",2000)
print(user1.summary())
#print(user1.withdraw(2500))
#print(user1.summary())
user1.deposit(100)
print(user1.summary())
print(user1.withdraw(500))  #None
print(user1.summary())

#ClassMethods --> we need to use @classmethod,work with class attributes using cls
#It is bounded to the class rather than instance,we use cls as its first parameter...

class Product:
    discount = 10   #class attribute
    @classmethod
    def set_discount(cls,new_discount):
        cls.discount = new_discount    #modifying the class attribute
print(Product.discount)
Product.set_discount(24)
print(Product.discount)

#Staticmethods --> it is a function placed inside a class
#for organization that receives neither self nor cls automatically
#Plain module level function,it is mainly used for format and
#rule checks,small calculations --> @staticmethod

class Product:
    @staticmethod
    def is_expensive(price):
        return price > 30000
print(Product.is_expensive(30000))
print(Product.is_expensive(50000))
'''
#CaseStudy --> Ecommerce Product class with attributes and methods
class Product:
    discount = 5  #Class Attribute (default discount for all products)
    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    def apply_discount(self):
        """Instance method"""
        self.price -= self.price * (self.discount/100)
    @classmethod
    def update_discount(cls,new_discount):
        """Class method:Update discount for all products"""
        cls.discount = new_discount
    @staticmethod
    def is_available(quantity):
        """Static Method:Checks if product is available"""
        return quantity > 0
#Creating Product instances
p1 = Product("Laptop",50000,10)
p2 = Product("Phone",20000,6)
print(p1.__dict__)
#apply discount
p1.apply_discount()
print(p1.price)
print(p1.__dict__)
#update discount
Product.update_discount(10)
p2.apply_discount()
print(p2.price)
print(p2.__dict__)
#check product quantity
print(Product.is_available(p1.quantity))
