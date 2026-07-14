from datetime import datetime
from datetime import time

now = datetime.now()# Get the current date and time
print(now)
today = datetime.today() # Get the current date
print(today)
date_object = datetime(2022, 1, 1) # Create a date object from a specific date
print(date_object)

# Extract individual date and time components
print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)
print(now.second)

now = datetime.now() # Extract time from datetime object
print("Current time is:", now.time())

t = time() # Create empty time object
print('Time', t)

# create time object with attribute names
t1 = time(hour=7, minute=10, second=34)
print("time is:", t1)

# time without attributes names
t2 = time(7, 10, 45)
print("time is:", t2)

# time with microseconds
t3 = time(7, 10, 45, 400437)
print("time is:", t3)
