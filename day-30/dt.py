'''
from datetime import date,time,datetime,timedelta

today = date.today()

print(today)
print(today.day)
print(today.month)
print(today.year)
print(today.weekday())
'''

'''
year,month,day = tuple(map(int,input("enter the DOB:").split('-')))

print(date(year,month,day))
'''

#from datetime import date,time,datetime,timedelta
'''
print(time(12,6,7))
'''
'''
from datetime import date,time,datetime,timedelta

now = datetime.now()

print(now)
print(now.day)
print(now.month)
print(now.year)
print(now.weekday())
print(now.hour)
print(now.minute)
print(now.second)
'''
'''
from datetime import date,time,datetime,timedelta

now = datetime.now()

print(now.strftime('%d/%m/%y'))
print(now.strftime('%d/%m/%Y'))
print(now.strftime('%H:%M:%S %d/%m/%Y'))
print(now.strftime('%d:%m:%Y%S %d/%m/%Y'))
print(now.strftime('%d:%m:%Y%S %I:%M:%S %d/%m/%Y'))
print(now.strftime('%a,%d:%m:%Y%S %I:%M:%S %d/%m/%Y'))
print(now.strftime('%A,%d:%m:%Y%S %I:%M:%S %d/%m/%Y'))
print(now.strftime('%A,%d:%b %m:%Y%S %I:%M:%S %d/%m/%Y'))
print(now.strftime('%A,%d%B %Y %I:%M:%S %p'))

'''
'''
from datetime import date,time,datetime,timedelta

now = datetime.now()
today = date.today()

d15 = now + timedelta(minutes=15)
h3 = now + timedelta(hours=3)
o7 = today + timedelta(days=7)

print(d15)
print(h3)
print(o7)
'''

