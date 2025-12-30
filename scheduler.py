from datetime import datetime, timedelta
from ai_estimator import estimate_time

def auto_schedule(tasks):
    start = datetime.now().replace(hour=9, minute=0)
    schedule = []

    for t in tasks:
        duration = estimate_time(t)
        schedule.append({
            "task": t,
            "time": start.strftime("%H:%M")
        })
        start += timedelta(minutes=duration + 10)

    return schedule
