# Python Study Tracker for General Studies
import math

# First, I'll be adding functions to my project
# Each function is specific and unique to the task attached to it
# I've also added a list for the specific class subject the student will be adding to the tracker

class_subject = ["math", "history", "science", "english",]

def choose_class_subject():
    
    class_subject = str(input("Which subject are you going to be studying?: "))
    if class_subject == "math":
        print(f"You've picked Math. Now we'll calculate how many hours you've committed to studying this subject.")
    elif class_subject == "history":
        print(f"You've picked History. Now we'll calculate how many hours you've committed to studying this subject.")
    elif class_subject == "science":
        print(f"You've picked Science. Now we'll calculate how many hours you've committed to studying this subject.")
    elif class_subject == "english":
        print(f"You've picked English. Now we'll calculate how many hours you've committed to studying this subject.")
    else:
        print(f"Invalid response. Please choose a subject from math, history, science, or english.")
        

choose_class_subject()

# This function will track study hours
# This function will also predict weekly, monthly, and quarterly study hours!

def get_study_hours_goal():


    # Track daily study hours
    daily_study_hours = float(input("Enter how many hours you've studied today: "))
    if daily_study_hours == 0:
        print(f"You haven't studied at all! Either you're a genius, or you're going to flunk out of college. You decide.")
    elif daily_study_hours >= 1:
        print(f"You've studied for {daily_study_hours} hours today. That's {daily_study_hours * 7} study hours per week.")
    else:
        print(f"Invalid response. Please respond with a number from 1-4.")
        return

    # Track weekly study hours
    weekly_study_hours = float(input("Enter how many hours you've studied this week: "))
    if weekly_study_hours == 0:
        print(f"You haven't studied at all! Either you're a genius, or you're going to flunk out of college. You decide.")
    elif weekly_study_hours >= 1:
        print(f"You've studied for {weekly_study_hours} hours this week. That's {weekly_study_hours * 4} study hours per month.")
    else:
        print(f"Invalid response. Please respond with a number from 1-28.")
        return

    # Track monthly study hours
    monthly_study_hours = float(input("Enter how many hours you've studied this month: "))
    if monthly_study_hours == 0:
        print(f"You haven't studied at all! Either you're a genius, or you're going to flunk out of college. You decide.")
    elif monthly_study_hours >= 1:
        print(f"You've studied for {monthly_study_hours} hours this month. That's {monthly_study_hours * 3} per semester.")
    else:
        print(f"Invalid response. Please respond with a number from 1-112.")
        return
    
get_study_hours_goal()

# Next, I'll be adding a list to my project
# Each study session will be stored as a dictionary inside a list

# Initialize an empty list to store study sessions
study_sessions = []

# Ask the user if they want to add a study session
study_session_question = input("Would you like to add a study session? (Y/N): ").strip().lower()

if study_session_question in ("n", "no"):
    print("No worries, good luck!")
elif study_session_question in ("y", "yes"):
    print("Okay, we'll save this study session!")

    # Ask for the subject
    study_session_saved = input("Which subject are you studying? ").strip().lower()

    
    valid_subjects = {"math", "science", "history", "english"}

    if study_session_saved in valid_subjects:
        study_sessions.append(study_session_saved)
        print(f"Study session for '{study_session_saved}' saved successfully!")
    else:
        print("Invalid subject. Please choose from: math, science, history, english.")
else:
    print("Invalid response. Please enter Y or N.")
     

while True:  
    study_session_hours = input("How many hours have you studied this session? ")
    
    
    if study_session_hours.lower() == 'done':
        break
    
    
    try:
        hours = float(study_session_hours)
        if hours < 0:
            print("Hours cannot be negative. Please try again.")
            continue
        print(f"You studied {hours} hours this session. Please type 'done' when you are finished with this study session.")
    except ValueError:
        print("Please enter a valid number.")


if study_sessions:
    print("\nYour saved study sessions:")
    for idx, subject in enumerate(study_sessions, start=1):
        print(f"{idx}. {subject}")
