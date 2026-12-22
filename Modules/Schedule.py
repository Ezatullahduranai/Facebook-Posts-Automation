from datetime import datetime, timedelta


def calculate_recurring_dates(start_date, count=5, interval_minutes=288):
    if count < 1:
        return []
    if isinstance(start_date, str):
        start = datetime.strptime(start_date, '%d/%m/%y %H:%M:%S')
    else:
        start = start_date
    return [start + timedelta(minutes=interval_minutes * index) for index in range(count)]
