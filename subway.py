#this fragment of code parses the subway data from Dnipro subway's official website and returns the data in a structured format

import datetime

#---------------------

#This part of code parses Dnipro subway's website to have schedule




#---------------------


#---------------------

#this part of code counts departure time

#schedules and server essential parts
weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
weekends = ['Saturday','Sunday']

schedule = {
    'Monday': ['05:45', '06:10', '06:35', '07:00', '07:30', '08:00', '09:15', '10:30', '12:00', '13:30', '15:00', '16:30', '17:00', '18:15', '19:30', '21:00', '22:30'],
    'Tuesday': ['05:45', '06:15', '06:45', '07:15', '08:00', '09:30', '10:45', '12:15', '13:45', '15:15', '16:45', '17:30', '18:30', '20:00', '21:30', '22:45'],
    'Wednesday': ['05:45', '06:20', '06:50', '07:20', '08:10', '09:40', '11:00', '12:30', '14:00', '15:30', '16:50', '17:40', '18:45', '20:15', '21:45', '22:50'],
    'Thursday': ['05:45', '06:10', '06:40', '07:10', '07:50', '09:20', '10:40', '12:10', '13:40', '15:10', '16:40', '17:20', '18:20', '19:50', '21:20', '22:40'],
    'Friday': ['05:45', '06:15', '06:45', '07:15', '08:00', '09:30', '11:00', '12:30', '14:00', '15:30', '17:00', '17:45', '18:30', '20:00', '21:30', '22:45'],
    'Saturday': ['06:00', '06:30', '07:00', '07:45', '08:30', '09:30', '11:00', '12:30', '13:30', '15:30', '17:00', '18:30', '20:00', '21:30', '22:30'],
    'Sunday': ['06:00', '06:45', '07:30', '08:15', '09:00', '10:00', '11:30', '13:00', '14:30', '16:00', '17:30', '19:00', '20:30', '22:00']
}



#finding out what time is it now
x = datetime.datetime.now()
current_day = x.strftime('%A')
current_time = x.strftime('%H:%M')

#counting...

    #the program which works with schedule

if current_day in schedule:
    try:
        list_of_diffs = []
        for i in schedule[current_day]:
            departure_time = i
            departure_hour, departure_minutes = departure_time.split(':')
            current_hour, current_minutes = current_time.split(':')
            hour_diff = int(departure_hour)-int(current_hour)
            minute_diff = int(departure_minutes)-int(current_minutes)
            total_time = minute_diff + hour_diff*60
            if total_time >= 0: 
                list_of_diffs.append(total_time)

            #counting the nearest value...
        
        final_time = min(list_of_diffs)
        
            #conditions
        if final_time > 0:
            print(f'The subway arrives in {final_time} minutes.')
        elif final_time == 0:
            print('Your train departs right now!')
        else:
            print('All the trains were departed!')
    except ValueError:
        print('All trains were departed!')

#---------------------




