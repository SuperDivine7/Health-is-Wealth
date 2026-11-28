# Import libraries
import sqlite3
import csv 

# Connect to SQLite
conn = sqlite3.connect('mylog.db')

# Create a cursor object
import os
print(os.path.abspath("mylog.db"))

cursor = conn.cursor()

# Sleep queries

cursor.execute("SELECT ROUND(AVG(sleep_hrs), 1) FROM daily_stats")
print("On average you sleep for", cursor.fetchone()[0], "hours per day.\n")

cursor.execute("SELECT MIN(sleep_hrs) FROM daily_stats")
print("The minimum sleep hours you recorded was", cursor.fetchone()[0], "hours. Not on. Let's do better!\n")

# Calorie queries

cursor.execute("SELECT ROUND(AVG(calories)) FROM daily_stats")
print("On average you consume", cursor.fetchone()[0], "calories per day.\n")

cursor.execute("SELECT MAX(calories) FROM daily_stats")
print("The maximum calories you consumed in one day was", cursor.fetchone()[0], "calories.","Good going!\n")

# Activity queries

cursor.execute("SELECT ROUND(AVG(activity_mins)) FROM daily_stats")
avg_activity = cursor.fetchone()[0]

print("On average you are active for", avg_activity, "minutes per day.")
if avg_activity < 30:
    print("You should try to be more active. Aim for at least 30 minutes of activity per day.")
else:
    print("Great job! You are meeting the recommended daily activity time for an adult.\n")

# Mood queries

cursor.execute("SELECT ROUND(AVG(mood), 0) FROM daily_stats")
mood = cursor.fetchone()[0]
if mood == 1:
    mood = "very bad"
elif mood == 2:
    mood = "bad"
elif mood == 3:
    mood = "neutral"
elif mood == 4:
    mood = "good"
elif mood == 5:
    mood = "very good"

print("On average, you described your mood as", mood, ". Keep up the good work!\n")

cursor.execute("SELECT date, mood FROM daily_stats WHERE mood > 3 ORDER BY mood DESC")
mood_list = cursor.fetchall()
print("Your best days were:\n", mood_list, "\n")

# Screentime Queries

cursor.execute("SELECT date, sleep_hrs, screen_time FROM daily_stats WHERE sleep_hrs < 7 ORDER BY screen_time DESC LIMIT 10")
screentime_list = cursor.fetchall()
print("This is your highest screentime on days where you didn't get the reccomended amount of sleep\n")
for record in screentime_list:
    print(record)

print("Those are some steep numbers...\n")


cursor.execute("SELECT MAX(screen_time), mood FROM daily_stats WHERE mood IS NOT NULL GROUP BY mood ORDER BY mood DESC")
mood2screen = cursor.fetchall()
print("Maximum screentime based on each mood:" )
for record in mood2screen:
    print(f"{record[0]} hours - Mood: {record[1]}/5")






conn.close()