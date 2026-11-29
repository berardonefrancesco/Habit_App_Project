from db import add_habit, complete_habit
from datetime import datetime

class Habit:
  """A habit that the user wants to complete periodically.

  :param name: name of the habit (e.g. 'Brush teeth')
  :param periodicity: 'daily' or 'weekly'
  :param creation_date: creation date as 'YYYY-MM-DD HH:MM:SS' (the current date and time if not given)"""

  def __init__(self, name, periodicity, creation_date: str = None):
    self.name = name
    self.periodicity = periodicity
    if not creation_date:
      creation_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    self.creation_date = creation_date
    self.completed_date = []

  def reset(self):
    """Remove all completion dates stored in this object."""
    self.completed_date = []

  def complete(self):
    """Check_off the habit now: remember the current date and time."""
    self.completed_date.append(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

  def __str__(self):
    return f"{self.name}: {self.completed_date}"

  def store(self, db):
    """Save the habit in the database."""
    add_habit(db, self.name, self.periodicity, self.creation_date)

  def add_event(self, db, date = None):
    """Save a completion of the habit in the database.

    :param date: completion date as 'YYYY-MM-DD HH:MM:SS' (the current date and time if not given)"""

    complete_habit(db, self.name, date)