''' One cause for speeding is the desire to shorten the time spent traveling.
Create a program that calculates the amount of time saved if you are traveling
with an average speed that is above the speed-limit as compared to traveling
with an average speed exactly at the speed-limit. As the user for the average
speed in miles per hour, speed limit in miles per hour and distance travelled in
miles. THE TIME SAVED SHOULD BE REPORTED IN MINUTES. Create a screen shot of out
put where your average speed is 80 mph, speed limit is 60 mph and distance
travelled is 100 miles. Your answer should indicate that you saved 25 minutes.'''

# Determine speed, distance, and speed limit
distance = float(input('What was the distance in miles? '))
speed = float(input('What was your average speed in miles/hour? '))
speed_limit = float(input('What was the speed limit in miles/hour? '))

# Calculate the time
time = distance / speed_limit
speed_time = distance / speed

# Convert from Miles/hr to Miles/Minute
minutes_per_hour = 60
timemin = time * minutes_per_hour
speedmin = speed_time * minutes_per_hour

print(f'Distance: {distance} miles')
print(f'Your speed: {speed} miles per hour')
print(f'The speed limit: {speed_limit}')
print(f'Speed limit time: {timemin:.2f} mins')
print(f'Your time: {speedmin:.2f} mins')

if speed > speed_limit:
    saved = timemin - speedmin
    print(f'You saved {saved:.2f} minutes ')
else:
    print('You saved no time')







