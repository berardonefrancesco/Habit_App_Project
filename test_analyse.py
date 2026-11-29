import pytest
from db import get_db, get_all_habits
from fixtures import load_predefined_habits
from analyse import (parse_date, longest_streak, calculate_habit_len, list_all_habits, habit_same_periodicity, calculate_habit_streak, calculate_max_streak)

@pytest.fixture
def db(tmp_path):
    """New and empty database for every test."""
    database = get_db(str(tmp_path / "test.db"))
    yield database
    database.close()

@pytest.fixture
def db_with_data(db):
    """Database with 5 predefined habits (test fixture data)."""
    load_predefined_habits(db)
    return db

def dates(*texts):
    return [parse_date(text) for text in texts]

# longest_streak

def test_parse_date_with_and_without_time():
    assert parse_date("2026-09-27") == parse_date("2026-09-27 18:30:00")

def test_strek_without_dates_is_zero():
    assert longest_streak([], "daily") == 0

def test_daily_streak_with_a_gap():
    days = dates("2026-09-27", "2026-09-28", "2026-09-30", "2026-10-01")
    assert longest_streak(days, "daily") == 2

def test_two_completions_on_the_same_day_count_once():
    days = dates("2026-09-27 10:00:00", "2026-09-27 18:00:00", "2026-09-28")
    assert longest_streak(days, "daily") == 2

def test_weekly_streak_breaks_when_a_week_is_missed():
    days = dates("2026-09-23", "2026-09-30", "2026-10-04", "2026-10-21")
    assert longest_streak(days, "weekly") == 2

def test_weekly_sunday_and_monday_are_different_weeks():
    assert longest_streak(dates("2026-09-27", "2026-09-28"), "weekly") == 2

# analytics with the predefined data

def test_five_predefined_habits_are_loaded(db_with_data):
    assert len(get_all_habits(db_with_data)) == 5

def test_loading_twice_does_not_create_duplicates(db_with_data):
    load_predefined_habits(db_with_data)
    assert len(get_all_habits(db_with_data)) == 5

def test_calculate_habit_len(db_with_data):
    assert calculate_habit_len(db_with_data, "Brush teeth") == 28
    assert calculate_habit_len(db_with_data, "Call family") == 3

def test_list_all_habits(db_with_data):
    assert list_all_habits(db_with_data) == [
        "Brush teeth", "Drink water", "Read", "Clean flat", "Call family"]

def test_habits_with_the_same_periodicity(db_with_data):
    assert habit_same_periodicity(db_with_data, "daily") == [
        "Brush teeth", "Drink water", "Read"]
    assert habit_same_periodicity(db_with_data, "weekly") == [
        "Clean flat", "Call family"]

def test_streak_of_every_predefined_habit(db_with_data):
    expected = {"Brush teeth": 28, "Drink water": 12, "Read": 5,
                "Clean flat": 4, "Call family": 2}
    for name, streak in expected.items():
        assert calculate_habit_streak(db_with_data, name) == streak

def test_streak_of_unknown_habit_is_zero(db_with_data):
    assert calculate_habit_streak(db_with_data, "Does not exist") == 0

def test_longest_streak_of_all_habits(db_with_data):
    assert calculate_max_streak(db_with_data) == 28

def test_longest_streak_with_no_habits_is_zero(db):
    assert calculate_max_streak(db) == 0