'''
Time,Datetime modules along with re module..

#time module --> it helps to get the basic time functionalities like script
#execution time and along with current time and so on..
import time
#print(dir(time)) #returns the list of all available methods
#print(time.time())  #Seconds since epoch time 1st Jan 1970
#Task:Execution time
start = time.time()
for i in range(100):
    print(i**2)
end = time.time()
print(f'Time taken for execution  is {(end-start)*1000} milliseconds')

#Current time --> ctime()
#print(time.ctime())  #returns in string format
#print(time.localtime())
result = time.localtime()
print(result)
d = result.tm_mday #day of the month
m = result.tm_mon
y = result.tm_year
print(f'Today is {d}-{m}-{y}')

#Datetime modules --> date and time functionalities,String Formatting
import datetime
#print(dir(datetime))

#Working with dates --> datetime module --> date class
from datetime import date
t = date.today()    #returns in year,month and day of month format
print(dir(t))
print(f"Today's date is {t}") 

#Creating a specific date

desired = date(2027,12,5)
print(f'Specific date is : {desired}')

#Extract year,month,day
#print("Year is",t.year)
#print("Month is",t.month)
#print("Day is:",desired.day)

#Find the day of week
print("Weekend (0-Monday,6-Sunday):",t.weekday())
print("Weekend (0-Monday,6-Sunday):",desired.weekday())
print("ISO Weekday (1-Monday,7-Sunday):",t.isoweekday())

#Working with time --> datetime --> time
from datetime import time
#Create a specific time
sp_time = time(17,20,35)
print(f'Specific time:',sp_time)
#Extracting hours,minutes
print("Hour:",sp_time.hour)
print("Minute:",sp_time.minute)
#print(time.tzname("IST"))
'''
#we can work with both date and time classes from datetime module
from datetime import datetime
now = datetime.now()    #datetime stamp
print("Current date and time is:",now)

#Formatting date and time --> strftime(),strptime()
#%Y --> Full year,%m --> Month (01-12),%d --> Day (01-31)
#%A --> Full weekdayname,%B --> Full month name
#strftime() --> String Format of time
f_date = now.strftime("%Y-%m-%d")
#print(f_date)
weekdayname = now.strftime("Today is %A")
#print(weekdayname)
#strftime() --> Stringpoint of time (input as string --> dateformat)
date_string = "08-03-2026 17:35"
parsed_date = datetime.strptime(date_string,"%d-%m-%Y %H:%M")
print("Parsed Date is",parsed_date)

#timedelta
from datetime import timedelta
#Adding 7 days
f_date = now + timedelta(days=7)
print(f_date)
p_date = now - timedelta(days=7,hours=2)
print(p_date)
