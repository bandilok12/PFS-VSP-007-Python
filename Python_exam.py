'''
Strings --> Most real world problems are text based..
Login Systems,chatbots,input validations..

a = "Python"

print(type(a))
print(len(a))
#String traversal
#for keyword
for char in a:
    print(char)

#while keyword
#initial position
start = 0
while start < len(a):
    print(a[start])
    start += 1
'''
#check palindrome for a given string
#even if you check in reverse order --> 'madam','mom','dad','malayalam','bob','eve'
#data = input()
#print(data)
'''
if data == data[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

#Above scenario is using slicing now we will do without slicing
reverse =""
for i in data:
    reverse=i+reverse
if reverse == data:
    print("Palindrome")
else:
    print("Not a palindrome")

#Task --> "codegnan vizag" --> return how many times 'n' is occuring
#you can take any character --> it should tell the count of it
#it should tell max count of it

data = input()
d = {}
for ch in data:
    if 'a' <= ch <= 'z':
        if ch in d:
            d[ch] += 1
        else:
            d[ch] = 1
m = max(d.values())
print(m)
for i,j in d.items():
    if j == m:
        print(i,j)

#Time Complexity --> O(n+k)
data = input()
max_count = 0
max_chars =[]
for ch in data:   #O(n)
    if ch =="":     #O(1)
        continue
    count = data.count(ch)      #O(n)
    print(count)
    if count>max_count:     #O(1)
        max_count = count
        max_chars = [ch]
    #print(max_count)
    #print(max_chars)
    elif count == max_count and ch not in max_chars:    #ch not in max --> O(k)
        max_chars.append(ch)
print(max_count)
print(max_chars)

#In above case our Time complexity has become O(n*(n+k)) --> O(n^2)
#We will optimise it to O(n) Time and Auxiliary space as O(1)
#we will assume chars are only alphabets --> 26
data = input().lower()
freq = [0] * 26
#print(freq)
for ch in data:
    if 'a' <= ch <= 'z':
        freq[ord(ch) - ord('a')] += 1
        #print(freq)
max_count = max(freq)
print(max_count)
for i in range(26):
    if freq[i] == max_count:
        print(chr(i + ord('a')),max_count)

#Regardless of input string length we are always use only 26 slots
#time complexity --> O(n),Space --> O(1)

items = [("pen",4),("book",2),("pen",3),("file",5),("book",1)]
inventory = {}
#for name,qty in items:
#    inventory[name] = inventory.get(name,0)+qty
for name,qty in items:
    if name in inventory:
        inventory[name] = inventory[name] + qty
    else:
        inventory[name] = qty
print(inventory)

def accept_issues():
    """Issues description"""
    description = []
    for i in range(5):
        issue = input(f"Enter the issue {i+1}:")
        description.append(issue)
    return description

Output:
Enter the issue 1:The login is slow
Enter the issue 2:Login error and it is slow response
Enter the issue 3:The payment is slow
Enter the issue 4:payment is not debited
Enter the issue 5:Login limit reached
['The login is slow', 'Login error and it is slow response', 'The payment is slow', 'payment is not debited', 'Login limit reached']

def count_words(descriptions):
    """Count words"""
    stop_words = {'is','a','an','the','and','to'}
    freq = {}
    for description in descriptions:
        #Ignore the cases (upper/lower)
        description = description.lower()
        #replace the punctuations with spaces
        for symbol in ".,!?;-":
            description = description.replace(symbol," ")
        words = description.split()
        for word in words:
            if word not in stop_words:
                freq[word] = freq.get(word,0)+1
    return freq
descriptions = accept_issues()
print(count_words(descriptions))
'''
def display_results(freq):
    """Display the top 3 frequently occurring words"""
    sorted_words = sorted(freq.items(),key=lambda x:(-x[1],x[0]))
    print("\nTop 3 frequently occurring words")
    for word,count in sorted_words[:3]:
                          print(word,":",count)
    print("\nTotal unique meaningful words:",len(freq))
freq = {'login': 3, 'slow': 3, 'error': 1, 'it': 1, 'giving': 1, 'response': 1, 'payment': 2, 'not': 1, 'debited': 1, 'limit': 1, 'reached': 1}
display_results(freq)

















