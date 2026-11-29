import sqlite3
from datetime import datetime, timedelta

def get_db(name='main.db'):
    """Open the database (creating the tables if needed) and return it."""
    db = sqlite3.connect(name)
    create_tables(db)
    return db

def create_tables(db):
    """Create the habit and tracker tables if they do not exist yet."""
    cur = db.cursor()
    cur.execute("""CREATE TABLE if NOT EXISTS habit (
        name TEXT PRIMARY KEY,
        periodicity TEXT,
        creation_date TEXT)""")
    cur.execute("""CREATE TABLE if NOT EXISTS tracker (
        date TEXT,
        habitName TEXT,
        FOREIGN KEY (habitName) REFERENCES habit(name))""")
    db.commit()

def add_habit(db, name, periodicity,creation_date=None):
    """Save a new habit. THe creation date in 'now' if not given."""
    if not creation_date:
        creation_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cur = db.cursor()
    cur.execute("INSERT INTO habit VALUES (?, ?, ?)", (name, periodicity,creation_date))
    db.commit()

def delete_habit(db,name):
    """Delete a habit and all its completion events."""
    cur = db.cursor()
    cur.execute("DELETE FROM tracker WHERE habitName=?",(name,))
    cur.execture("DELETE FROM habit WHERE name=?",(name,))
    db.commit()

def complete_habit(db, name, completion_date=None):
    """Save a completion event. The date is 'now' if not given."""
    if not completion_date:
            completion_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cur = db.cursor()
    cur.execute("INSERT INTO tracker VALUES (?, ?)", (completion_date, name))
    db.commit()

def get_habit_data(db, name):
    """Return all completion events of one habit as (date, habitName)."""
    cur = db.cursor()
    cur.execute("SELECT * FROM tracker WHERE habitName=?", (name,))
    return cur.fetchall()

def get_specific_periodicity(db, periodicity):
    """Return all habits with the given periodicity."""
    cur = db.cursor()
    cur.execute("SELECT * FROM habit WHERE periodicity=?", (periodicity,))
    return cur.fetchall()

def get_all_habits(db):
    """Return all habits as (name, periodicity, creation_date)."""
    cur = db.cursor()
    cur.execute("SELECT * FROM habit")
    return cur.fetchall()
