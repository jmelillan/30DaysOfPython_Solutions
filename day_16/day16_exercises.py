# Day 16 - Exercises

from datetime import datetime

# 1 - Get the current day, month, year, hour, minute and timestamp from datetime module
now = datetime.now()
day = now.day
month = now.month
year = now.year
hour = now.hour
minute = now.minute
timestamp = now.timestamp()
print(day)
print(month)
print(year)
print(hour)
print(minute)
print("timestamp:", timestamp)

# 2 - Format the current date using this format: "%m/%d/%Y, %H:%M:%S")
t1 = now.strftime("%m/%d/%Y, %H:%M:%S")
print(t1)

# 3 - Today is 5 December, 2019. Change this time string to time
date_string = "5 December, 2019"
date_timeform = datetime.strptime(date_string, "%d %B, %Y")
print("date in time format:", date_timeform)

# 4 - Calculate the time difference between now and new year
new_year = datetime(year=2027, month=1, day=1, hour=0, minute=0, second=0)
time_to_newyear = new_year - now
print(time_to_newyear)

# 5 - Calculate the time difference between 1 January 1970 and now
time_old = datetime(year=1970, month=1, day=1)
timediff = now - time_old
print(timediff)