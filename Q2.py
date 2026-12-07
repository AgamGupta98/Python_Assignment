# Q2. Time format question
print("Agam Gupta")
print("Class : CSE - 5TH A & Roll No: 0863CS241017")
print("--------------------------------")
print("Output:")
time = input("Enter the time in HH:MM: ")
hour = int(time[:2])
min = int(time[3:])
if hour >24 or min >59:
    print("Invalid time")
elif hour ==24:
    if min ==0:
        print('Time is 12:00 AM')
    else:
        print('Invalid time')
elif hour ==0 and min <60:
    print(12, ":", min, "AM")
elif hour <12 and min <60:
    print(hour, ":", min, "AM")
elif hour >12 and hour < 24:
    hour = hour-12
    print(hour, ":",min, "PM")
else:
    print("Invalid time")


