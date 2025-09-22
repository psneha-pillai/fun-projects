import time
timestamp=time.strftime('%H:%M:%S')
print(timestamp)
hour=int(time.strftime('%H'))
print(hour)
if (hour>0 and hour<12):
    print("Good Moring")
elif(hour>=12 and hour<17):
    print("Good Afternoor")
elif(hour>=17 and hour<=23):
    print("Good night")
else:
    print("ITS MIDNIGHT")
    