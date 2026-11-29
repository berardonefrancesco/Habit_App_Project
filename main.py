import questionary
from db import get_db, delete_habit, get_all_habits
from habit import Habit
from analyse import (list_all_habits, habit_same_periodicity, calculate_habit_streak, calculate_max_streak)
from fixtures import load_predefined_habits

def choose_habit(db, message):
    """ASk the user to pick one of the existing habits. Return its name."""
    names = list_all_habits(db)
    if not names:
        print("There are no habits yet.")
        return None
    return questionary.select(message,choices=names).ask()

def create_habit(db):
    """Ask for name and periodicity, then save a new habit."""
    name = questionary.text("Name of the new habit:").ask()
    if not name or not name.strip():
        print("The name cannot be empty.")
        return
    name = name.strip()
    if name in list_all_habits(db):
        print("A habit with this name already exists.")
        return
    periodicity = questionary.select(
        "How often do you want to complete it?",
        choices=["daily", "weekly"]
    ).ask()
    if periodicity is None:
        return
    habit = Habit(name, periodicity)
    habit.store(db)
    print(f"Habit '{name}' created ({periodicity}).")

def complete_habit_menu(db):
    """Check-off a habit: save a completion at the current date and time."""
    name = choose_habit(db, "Which habit did you complete?")
    if name is None:
        return
    periodicity = dict((h[0],h[1]) for h in get_all_habits(db))[name]
    habit = Habit (name, periodicity)
    habit.add_event(db)
    print(f"Great job! '{name}' checked-off.")

def delete_habit_menu(db):
    """Delete a habit (and its completions) after asking confirmation."""
    name = choose_habit(db, "Which habit do you want to delete?")
    if name is None:
        return
    if questionary.confirm(f"Do you really want to delete the habit '{name}'?").ask():
        delete_habit(db,name)
        print(f"Habit '{name}' deleted.")

def analyse_menu(db):
    """Show the results of the analytics functions."""
    choice = questionary.select(
        "What do you want to know?",
        choices=[
            "List of all currently tracked habits",
            "List of all habits with the same periodicity",
            "Longest run streak of all habits",
            "Longest run streak for a given habit",
        ]
    ).ask()
    if choice == "List if all the currently tracked habits":
        print(list_all_habits(db))
    elif choice == "List of all habits with the same periodicity":
        periodicity = questionary.select(
            "Whcih periodicity?", choices=["daily", "weekly"]).ask()
        print(habit_same_periodicity(db,periodicity))
    elif choice == "Longest run streak of all habits":
        print(f"Longest streak: {calculate_max_streak(db)}")
    elif choice == "Longest run streak for a given habit":
        name = choose_habit(db,"Which habit?")
        if name is not None:
            print(f"Longest streak of '{name}': " f"{calculate_habit_streak(db,name)}")

def cli():
    """Main loop of the habit tracker."""
    db = get_db()
    if not list_all_habits(db):
        load_predefined_habits(db)
        print("Loaded 5 predefined habits with 4 weeks of example data.")

    while True:
        choice = questionary.select(
            "What do you want to do?",
            choices=["Create habit", "Complete habit", "Delete habit", "Analyse", "Exit"]
        ).ask()
        if choice == "Create habit":
            create_habit(db)
        elif choice == "Complete habit":
            complete_habit_menu(db)
        elif choice == "Delete habit":
            delete_habit_menu(db)
        elif choice == "Analyse":
            analyse_menu(db)
        else:
            print("Bye")
            break

if __name__ == '__main__':
    cli()