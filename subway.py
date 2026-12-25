#this fragment of code parses the subway data from Dnipro subway's official website and returns the data in a structured format

import datetime
import requests

#---------------------

weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
weekends = ['Saturday','Sunday']

x = datetime.datetime.now()
current_day = x.strftime('%A')
current_time = x.strftime('%H:%M')

schedule = {
    'Monday':['10:00','12:00','17:00'],
    'Tuesday':['3:00','11:00','16:00'],
    'Wednesday':['4:00','15:00','23:00'],
    'Thursday':['0:00','12:00','17:00'],
    'Friday':['17:00','19:00','20:00'],
    'Saturday':['10:00','12:00','17:00'],
    'Sunday': ['8:00','11:00','12:00'],
}

#greetings
print('Hello, my name is ScheduleHelper!')
print('initiating your time and looking for your schedule...')

departure_time = '18:00'
current_hour, current_minutes = current_time.split(':')
departure_hour, departure_minutes = departure_time.split(':')

#counting...
hour_diff = int(departure_hour)-int(current_hour)
minute_diff = int(departure_minutes)-int(current_minutes)
if minute_diff > 0:
    print(f'Your train arrives at {departure_time}, so, you have {hour_diff} hours and {minute_diff} minutes.')
elif minute_diff < 0 and hour_diff >= 1:
    hour_diff -= 1
    minutes_diff = 60+minute_diff 
    print(f'Your train arrives at {hour_diff} hours and {minutes_diff} minutes')
elif hour_diff <= 0 and minute_diff < 0:
    minutes_diff = 60+minute_diff
    print(f'Your train arrives in {minutes_diff} minutes.')






