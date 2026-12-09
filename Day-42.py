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
'''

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
