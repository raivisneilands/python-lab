import db_ops
from datetime import datetime, timedelta

def get_available_dates(cursor):
    planned_appointmets = db_ops.get_planned_appointments(cursor)

    available = []

    today = datetime.today().astimezone()
    tomorrow = today + timedelta(days=1) # to start from tomorrow as today can be already over

    print('\nNon-available dates:')
    for item in planned_appointmets:
        print(f'{item[2]}')
    
    while (len(available) < 15 + len(planned_appointmets)):
        if (tomorrow.weekday() == 1):
            available.append(str(tomorrow.replace(hour=10, minute=0, second=0, microsecond=0)))
            available.append(str(tomorrow.replace(hour=14, minute=0, second=0, microsecond=0)))
        if (tomorrow.weekday() == 3):
            available.append(str(tomorrow.replace(hour=9, minute=0, second=0, microsecond=0)))
            available.append(str(tomorrow.replace(hour=13, minute=0, second=0, microsecond=0)))
            available.append(str(tomorrow.replace(hour=16, minute=0, second=0, microsecond=0)))

        tomorrow += timedelta(days=1)

    tomorrow = today + timedelta(days=1) # reset back to today + 1

    if (planned_appointmets): 
        for i in range(21):
            if (tomorrow.weekday() == 1): # Tuesday
                early = str(tomorrow.replace(hour=10, minute=0, second=0, microsecond=0))
                late = str(tomorrow.replace(hour=14, minute=0, second=0, microsecond=0))

                for app in planned_appointmets:
                    if (early == app[2]):
                        available.remove(early)
                        
                    if (late == app[2]):
                        available.remove(late)
                
            if (tomorrow.weekday() == 3): # Thursday
                early = str(tomorrow.replace(hour=9, minute=0, second=0, microsecond=0))
                middle = str(tomorrow.replace(hour=13, minute=0, second=0, microsecond=0))
                late = str(tomorrow.replace(hour=16, minute=0, second=0, microsecond=0))

                for app in planned_appointmets:
                    if (early == app[2]):
                        available.remove(early)

                    if (middle == app[2]):
                        available.remove(middle)

                    if (late == app[2]):
                        available.remove(late)

            tomorrow += timedelta(days=1)

    print('\nAVAILABLE DATES:')
    for i, item in enumerate(available):
        print(f'{i:>2}: {item}')

    return available