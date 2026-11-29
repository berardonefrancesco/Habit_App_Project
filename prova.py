from analyse import parse_date, longest_streak
dates = [parse_date(d) for d in ["2026-09-27", "2026-09-28", "2026-09-30", "2026-10-01"]]
print(longest_streak(dates, "daily"))   # deve stampare 2