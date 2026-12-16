"""
Encapsulation,Inheritance,Polymorphism
Abstraction --> it is the process of hiding unnecessary and only showing required details..
It is mainly used in Modules by taking help of built-in module --> abc module --> ABC class
It separates what an object does from how it does,making large codebases easier to
understand,maintain and scale..


#Now let us take a scenario of Instagram --> Upload Photo,Video,make reel...
#It ensures all types follow same structure
import abc
#print(dir(abc))
from abc import ABC,abstractmethod
class Content(ABC):  #ABC --> Marks the class as an abstract class
    @abstractmethod     #Makes the method compulsory for all child classes
    def upload(self):
        pass
class Photo(Content):
    def upload(self):
        print(f'Photo is Uploading')
        print(f'Compressing Photo')
        print(f'Uploaded Photo with captions')
    #pass  #it raises TypeError
class Video(Content):
    def upload(self):
        print(f'Video is Uploaded')
        print(f'Encoding the video')
        print(f'Video is compressed without losing quality and uploaded')
    #pass
contents = [Photo(),Video()]
for content in contents:
    content.upload()


class Content(ABC):  #ABC --> Marks the class as an abstract class
    @abstractmethod     #Makes the method compulsory for all child classes
    def upload(self):
        pass
class Photo(Content):
    '''def upload(self):
        print(f'Photo is Uploading')
        print(f'Compressing Photo')
        print(f'Uploaded Photo with captions')'''
    pass  #it raises TypeError
class Video(Content):
    def upload(self):
        print(f'Video is Uploaded')
        print(f'Encoding the video')
        print(f'Video is compressed without losing quality and uploaded')
    #pass
#contents = [Photo(),Video()]
#for content in contents:
#    content.upload()
photo = Photo()
photo.upload()
"""

#Payment Scenario
from abc import ABC,abstractmethod
class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self,amount):
        pass  #subclass must define different payment option
    def receipt(self,amount):
        #Concrete method shared by all subclasses
        print(f'Processed Payment of {amount}')
class UPIPayment(PaymentProcessor):
    def pay(self,amount):
        print(f'Connecting to UPI gateway for {amount}...')
        self.receipt(amount)
class CardPayment(PaymentProcessor):
    def pay(self,amount):
        print(f'Authorizing card for {amount}')
        self.receipt(amount)
upi = UPIPayment()
upi.pay(1000)
card = CardPayment()
card.pay(5500)
        
#Abstraction --> Hides implementation functionality and shows only relevant
#What the object does
#Encapsulation --> Bundles the data and methods together while
#restricting direct access.. --> How the data is protected..

