import pytz
from datetime import datetime
current_datetime = datetime.now()
print("Current Date and Time:", current_datetime)
local_timezone = pytz.timezone('America/New_York')
localized_time = current_datetime.astimezone(local_timezone)

print(pytz.all_timezones)
print("Local Time (New York):", localized_time)
