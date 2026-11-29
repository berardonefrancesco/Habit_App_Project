from datetime import datetime
from db import get_all_habits, get_habit_data

def parse_date(text):
    """Turn a text like '2026-09-27' or '2026-09-27 18:30:00' into a date."""
    return datetime.strptime(text[:10], "%Y-%m-%d").date()

def period_number(day,periodicity):
    """Give a number to the period (day or week) that a date belongs to."""
    if periodicity == "daily":
        return day.toordinal()
    return (day.toordinal() - 1) // 7 #weekly

def longest_streak(dates,periodicity):
    """Return the longest streak of consecutive periods with a completion."""
    numbers = sorted(set(period_number(d,periodicity) for d in dates))
    if not numbers:
        return 0 
    best = 1
    current = 1
    for i in range(1,len(numbers)):
        if numbers[i] == numbers[i-1]+1:
            current +=1
        else:
            current = 1
        if current > best:
            best = current
    return best

def calculate_habit_len(db, habit):
    """Return how many times a habit was completed.

    :param db: an initialized sqlite3 database connection
    :param habit: name of the habit present in the db
    :return: number of completion events
    """
    return len(get_habit_data(db, habit))

def list_all_habits(db):
    """Return the names of all currently tracked habits."""
    return list(map(lambda habit: habit[0],get_all_habits(db)))

def habit_same_periodicity(db, periodicity):
    """Return the names of all habits with the given periodicity."""
    same = filter(lambda habit: habit[1] == periodicity, get_all_habits(db))
    return list(map(lambda habit: habit[0], same))

def calculate_habit_streak(db, name):
    """Return the longest streak of one habit (0 if it does not exist)."""
    found = list(filter(lambda habit: habit[0] == name, get_all_habits(db)))
    if not found:
        return 0
    periodicity = found[0][1]
    dates = list(map(lambda row: parse_date(row[0]), get_habit_data(db, name)))
    return longest_streak(dates, periodicity)

def calculate_max_streak(db):
    """Return the longest streak among all habits (0 if there are none)."""
    streaks = map(lambda habit: calculate_habit_streak(db, habit[0]),
                  get_all_habits(db))
    return max(streaks, default=0)