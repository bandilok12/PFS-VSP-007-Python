'''
Regular Expressions---> A Regular Expression (RegEx) is a sequence of characters
that defines a search pattern. It is used to search, find, match, extract, validate and
replace text efficiency..

Python provides a built-in-module-in module--> re --> Web Development,
Data Validation, Data Cleaning and Text Processing

#\w--->Any word character (letters,underscore,digits)----> [a-zA-Z0-9]
#\d----> Any digit [0-9]
#\W----> Any non word character (spaces,symbols) --->[^a-zA-Z0-9]
#\D----->Any non digit ------>[^0-9]
#\s------->   Any whitespace  characters---->[\t\n\r]

import re
text="Order ID: 4325"
result = re.search('\d+',text)
print(result)
print(result.start()) #returns the index of the start of the substring
print(result.group()) #returns the grouped object
print(result.end()) #returns the index of end of the substring

a="\n"
print(a)
print(len(a))
b=r"\n" #A new string tells python to treat backlashes (\) also as a character
print(b)
print(len(b)) #python treats \ and n as two characters

#Regular Expression functions----->re.match(),re.search(),re.findall()
#re.fullmatch(),re.sub(),re.split()....

#re.match()----> checks whether the pattern matches only at the beginning
#of the string....If the beginning matches -----> It returns a match object

result="Hello World"
g=re.match(r"Hell",result)
print(g)
if g:
    print("Match is Found")
else:
    print("No Match")

#re.search()---> searches the entire string and returns only the first
#occurance of the pattern

text="Codegnan is of 9 years old "
result=re.search(r"\d+",text)
print(result)
print(result.group())
h=re.findall(r'\d',text)
print(type(h))
print(*h)

subjects="Python 3 Java 2 C++ 23 HTML 5 CSS 3"
#from above case get all tech stack names
stack=re.findall(r'\w+',subjects)
stack=re.findall(r'[A-Za-z]+',subjects)
print(stack)
versions=re.findall(r'[0-9]+',subjects)
print(versions)


#re.finditer(), re.sub(), re.compile(), re.split()

#re.finditer() ---> returns an iterator of match objects. Each match object
#contains info such as ---> mactched text, starting index, ending index

#we will use it when we need both matched value and its positions

text="Python 45 Aptitude 6\0 FastAPI 45"
result=re.finditer(r"[A-Za-z]+", text)
print(result)
#print(*result)
for i in result:
    print(i.group(),i.start(),i.end())

#You have text as below get only special characters from it
text="Python@123#"
result=re.findall(r"\w+",text)
print(result)
k=re.findall(r"^\w+",text)
print(k)
l=re.findall(r"\W+",text) #it returns symbols as \W--> matches it
print(l)
print(*l)

import re
#res.sub() --> it will substitute the given matched pattern
#replaces the matched text --> replaces all the occurances

text = "I love cat and the cat is in the room,the cat is sleeping."
result = re.sub(r"cat","dog",text)
print(result)
g = re.sub(r"\s","$",text) #where ever we have space it will be replaced
print(g)
text = "Python 45days Codegnan9 years"
j = re.sub(r'\d',"**",text)
print(j)
h = re.sub(r'\w','*',text)
print(h)
p = re.sub(r'\D','*',text)
print(p)
t = re.sub(r'\W','*',text)
print(t)


#re.fullmatch() --> checks whether the entire string matches the given pattern 
#-->mainly used in data validations such as Email Validation,Mobile Number,
#PAN Validation,Aadhaar Validation

result = re.fullmatch(r'\d{10}',"9102387929")
print(result)
print(result.group())
#Mobile Number Validation --> Must start with 6,7,8 or 9
#must contain only 10 digits
mobile = input("Enter the mobile number:")
if re.fullmatch(r"^[6-9]\d{9}$",mobile):
    print("Valid Mobile Number")
    with open("data.txt","w") as f:
        f.write(mobile)
else:
    print("Invalid Mobile Number")

#Email ID Validation
#^ --> beginning of the string
#[A-Za-z0-9._%+-]+ --> Username
#@ --> Mandatory symbol
#[A-Za-z0-9.-]+ Domain names
#\. --> Dot
#[A-Za-z]{2,} --> Domain name extensions (.com,.in,.org,etc..)
#$ --> End of string

email = input("Enter the email:")
if re.fullmatch(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$",email):
    print("Valid Email")
else:
    print("Invalid Email")

#re.split(),re.compile()
#re.split() --> splits a string wherever the given pattern matches 
text = "apple,banana;orange,grapes:kiwi"
result = re.split(r"[,:;]",text)
print(result)

#re.compile() --> when the same pattern is used many times in a program
text = "Python 30 Aptitude 20 SQL 20 Softskills 15 Problem Solving 15"
pattern = re.compile(r"[A-Za-z]+")
print(pattern)
for i in pattern.findall(text):
    print(i)
for i in pattern.finditer(text):
    print(i.group(),i.start(),i.end())
'''
#Tasks:
import re
#PAN Validation --> Validate the input as PAN Number
'''
pan = input("Enter PAN Number: ")
if re.fullmatch(r"^[A-Z]{5}[0-9]{4}[A-Z]$",pan):
    print("Valid PAN Number")
else:
    print("Invalid PAN Number")

#Aadhaar Validation --> must contain 12 digits
aadhaar = input("Enter Aadhaar Number: ")
if re.fullmatch(r"^[2-9]\d{11}$",aadhaar):
    print("Valid Aadhaar Number")
else:
    print("Invalid Aadhaar Number")
'''
#Username validation --> only alphabets,digits,underscore,no spaces,no symbol
username = input("Enter Username: ")
if re.fullmatch(r"^\w+$",username):
    print("Valid Username")
else:
    print("Invalid Username")
