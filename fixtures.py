from datetime import date, timedelta
from db import add_habit, complete_habit, get_all_habits

#First day of the example data is Monday Oct 5th. The data covers 4 weeks (28 days).
START = date(2026,10,5)

# (name, periodicity, list of day numbers (0-27) on which it was completed)
PREDEFINED_HABITS = [
    ("Brush teeth", "daily", list(range(28))),
    ("Drink water", "daily", [d for d in range(28) if d not in (6, 7, 20)]),
    ("Read", "daily", [d for d in range(28) if d % 7 not in (5, 6)]),
    ("Clean flat", "weekly", [2, 9, 16, 23]),
    ("Call family", "weekly", [1, 8, 22]),
]

def day_to_text(day_number):
    """Return the date of the given day number as 'YYYY-MM-DD 08:00:00'."""
    day = START + timedelta(days=day_number)
    return day.strftime("%Y-%m-%d") + " 08:00:00"

def load_predefined_habits(db):
    """Save the 5 predefined habits with 4 weeks of example data.

    Habits that already exist in the database are skipped.
    """
    existing = [habit[0] for habit in get_all_habits(db)]
    for name, periodicity, days in PREDEFINED_HABITS:
        if name in existing:
            continue
        add_habit(db, name, periodicity, day_to_text(0))
        for day_number in days:
            complete_habit(db, name, day_to_text(day_number))