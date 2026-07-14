#from module import class/submodule
from datetime import datetime

# Get current Date and time
current_Date = datetime.now()
print('Current Date:', current_Date)

# convert to string and print in different formats
# Represent Dates in numerical format
print("dd-mm-yyyy HH:MM:SS:", current_Date.strftime("%d-%m-%Y %H:%M:%S"))
print("dd-mm-yyyy:", current_Date.strftime("%d-%m-%Y"))
print("dd-mm-yy Format:", current_Date.strftime("%d-%m-%y"))

year = current_Date.strftime("%Y")
print("year:", year)

month = current_Date.strftime("%m")
print("month:", month)

day = current_Date.strftime("%d")
print("day:", day)

time = current_Date.strftime("%H:%M:%S")
print("time:", time)

date_time = current_Date.strftime("%m/%d/%Y, %H:%M:%S")
print("date and time:",date_time)

type(date_time)