from datetime import datetime

def parse_date(text):
    """Turn a text like '2026-09-27' or '2026-09-27 18:30:00' into a date."""
    return datetime.strptime(text[:10], "%Y-%m-%d").date()

def period_number(day,periodicity):
    """Give a number to the period (day or week) that a date belongs to."""
    if periodicity == "daily":
        return day.toordinal()
    return (day.toordinal() - 1) // 7 #weekly

def longest_streak(dates,periodicity):
    """Return the longest strak of consecutive periods with a completion."""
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
