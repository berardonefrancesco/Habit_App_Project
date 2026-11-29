import os
import pytest
from habit import Habit
from db import (get_db, add_habit, complete_habit, get_all_habits, get_habit_data, delete_habit)
from analyse import calculate_habit_len, calculate_habit_streak

@pytest.fixture
def db(tmp_path):
    """New and empty database for every test."""
    database = get_db(str(tmp_path / "test.db"))
    yield database
    database.close()

def test_new_habit_has_name_periodicity_and_creation_date():
    habit = Habit("Run","daily")
    assert habit.name == "Run"
    assert habit.periodicity == "daily"
    assert len(habit.creation_date) == 19 #'YYYY-MM-DD HH:MM:SS'
    assert habit.completed_date == []

def test_complete_adds_a_date():
    habit = Habit("Run", "daily")
    habit.complete()
    habit.complete()
    assert len(habit.completed_date) == 2

def test_reset_removes_all_dates():
    habit = Habit("Run", "daily")
    habit.complete()
    habit.reset()
    assert habit.completed_date == []

def test_store_saves_the_habit(db):
    Habit("Run", "weekly", "2026-10-05 08:00:00").store(db)
    assert get_all_habits(db) == [("Run", "weekly", "2026-10-05 08:00:00")]

def test_add_event_saves_completions(db):
    habit = Habit("Run", "daily")
    habit.store(db)
    habit.add_event(db)
    habit.add_event(db,"2026-10-05 08:00:00")
    assert len(get_habit_data(db, "Run")) == 2

def test_delete_habit_removes_habit_and_completions(db):
    habit = Habit("Run", "daily")
    habit.store(db)
    habit.add_event(db)
    delete_habit(db, "Run")
    assert get_all_habits(db) == []
    assert get_habit_data(db, "Run") == []

class Test_Habit:

    def setup_method(self):
        self.db = get_db("test.db")
        add_habit(self.db, "test_habit", "daily")
        #Here you can add test data
        complete_habit(self.db, "test_habit", "2026-09-27")
        complete_habit(self.db, "test_habit", "2026-09-28")
        complete_habit(self.db, "test_habit", "2026-09-30")
        complete_habit(self.db, "test_habit", "2026-10-01")

    def teardown_method(self):
        self.db.close()
        os.remove("test.db")

    def test_db_habit(self):
        data = get_habit_data(self.db, "test_habit")
        assert len(data) == 4

        count = calculate_habit_len(self.db, "test_habit")
        assert count == 4

    def test_streak(self):
        assert calculate_habit_streak(self.db, "test_habit") == 2