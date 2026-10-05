import calendar
from datetime import datetime

def totalday_calc()->int:
    today = datetime.today()
    month = today.month
    year = today.year

    day_in_mon = calendar.monthrange(year,month)
    return day_in_mon[1]

if __name__ == "__main__":
    total_days = totalday_calc()
    print(f"total days in this months: {total_days}")