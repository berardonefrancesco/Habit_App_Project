# Habit_App_Project
Python backend (with a simple command line interface) for a habit tracking app, built for the Object Oriented and Functional Programming with Python course project.

## What is it
A habit is a task that must be completed periodically (every day or every week).
With this app you can:

- create habits (daily or weekly) and delete them
- check-off a habit when you complete it
- analyse your habits: list them, filter by periodicity and see your streaks

A **streak** is the number of consecutive periods (days or weeks) in which a habit was completed at least once. If a whole period passes without a completion, the habit is *broken* and the streak starts again from 1. Weeks go from Monday to Sunday.

## Requirements

- Python 3.9 or later
- the packages in `requirements.txt` (`questionary` and `pytest`)

## Installation
```
git clone https://github.com/berardonefrancesco/Habit_App_Project.git
cd Habit_App_Project
pip install -r requirements.txt
```

## Usage
Start
```
python main.py
```
and use the arrow keys and Enter to choose an action:

| Menu entry | What it does |
|---|---|
| Create habit | asks for a name and a periodicity (daily / weekly) and saves the habit |
| Complete habit | choose a habit from the list: it is checked-off at the current date and time |
| Delete habit | choose a habit and confirm: the habit and its completions are deleted |
| Analyse | shows the analytics (see below) |
| Exit | closes the app |

On the first start the app loads **5 predefined habits** with 4 weeks of example data (see below). Data is saved in the file `main.db` (SQLite), so it is kept between sessions. To start again from the example data, delete `main.db`.

### Analytics

- list of all currently tracked habits
- list of all habits with the same periodicity
- longest run streak of all habits
- longest run streak for a given habit

### Predefined habits

Example data goes from 2026-10-05 (Monday) for 28 days.

| Habit | Periodicity | Longest streak |
|---|---|---|
| Brush teeth | daily | 28 |
| Drink water | daily | 12 |
| Read | daily | 5 |
| Clean flat | weekly | 4 |
| Call family | weekly | 2 |

## Tests
```
pytest .
```
The tests use the predefined habits as test fixture data.

## Project structure

| File | Content |
|---|---|
| `main.py` | command line interface |
| `habit.py` | the `Habit` class |
| `db.py` | database functions (SQLite) |
| `analyse.py` | analytics module (functional programming: `map`, `filter`, `lambda`) |
| `fixtures.py` | the 5 predefined habits with 4 weeks of example data |
| `test_habit.py`, `test_analyse.py` | unit tests |