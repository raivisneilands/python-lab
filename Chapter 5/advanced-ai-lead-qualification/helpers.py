import db_ops
from datetime import datetime, timedelta, time
from zoneinfo import ZoneInfo

RIGA_TZ = ZoneInfo("Europe/Riga")

SCHEDULE = {
    1: [time(10, 0), time(14, 0)],           # Tuesday
    3: [time(9, 0), time(13, 0), time(16, 0)] # Thursday
}


def get_available_dates():
    planned_appointments = db_ops.get_appointments() or []

    now = datetime.now(RIGA_TZ)

    booked = {
        app["datetime"].astimezone(RIGA_TZ)
        for app in planned_appointments
        if app["datetime"].astimezone(RIGA_TZ) > now
    }

    available = []

    for offset in range(1, 22):
        day = now.date() + timedelta(days=offset)

        if day.weekday() not in SCHEDULE:
            continue

        for slot_time in SCHEDULE[day.weekday()]:
            slot = datetime.combine(day, slot_time, tzinfo=RIGA_TZ)
            available.append(slot)

    return [
        slot
        for slot in available
        if slot not in booked
    ]