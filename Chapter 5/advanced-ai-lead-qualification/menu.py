import db_ops
from zoneinfo import ZoneInfo

def menu():
    user_choice = ''
    while (user_choice != '4'):
        print(
            "\n1 - Show processed leads\n"
            "2 - Show booked calls\n"
            "3 - Show notifications\n"
            "4 - Exit\n"
        )
        user_choice = input('Enter your choice: ')

        match user_choice:
            case '1':
                leads = db_ops.get_processed_leads()

                if (not leads):
                    print('No leads were found')
                    continue

                print(f'{'Nr.':<4}{'Customer':<20}{'Company':<20}{'Service':<40}{'Status':<20}{'Qualification':<20}{'Decision':<20}')
                for index, lead in enumerate(leads, start=1):
                    print(
                        f'{index:<4}'
                        f'{lead['customer']:<20}'
                        f'{lead['company']:<20}'
                        f'{lead['service']:<40}'
                        f'{lead['status'] if lead['status'] else "None":<20}'
                        f'{lead['qualification']:<20}'
                        f'{lead['decision'] if lead['decision'] else "Not required":<20}'
                    )

            case '2':
                appointments = db_ops.get_appointments()

                if (not appointments):
                    print('No appointments were found.')
                    continue

                print(f'{'Nr.':<4}{'Date':<25}{'Customer':<20}{'Company':<20}{'Email':<40}')
                for index, app in enumerate(appointments, start=1):
                    print(
                        f'{index:<4}'
                        f'{app['datetime'].astimezone(ZoneInfo('Europe/Riga')).strftime('%d.%m.%Y %H:%M:%S'):<25}'
                        f'{app['customer']:<20}'
                        f'{app['company']:<20}'
                        f'{app['email']:<40}'
                    )

            case '3':
                notifications = db_ops.get_notifications()
                
                if (not notifications):
                    print('No notifications were found.')
                    continue
                
                print(f'{'Nr.':<4}{'Type':<30}{'Recipient':<20}{'Status':<20}')
                for index, notif in enumerate(notifications, start=1):
                    print(
                        f'{index:<4}'
                        f'{notif['notification_type'].replace("_", " ").capitalize():<30}'
                        f'{notif['recipient'].replace("_", " ").capitalize():<20}'
                        f'{notif['status'].replace("_", " ").capitalize():<20}'
                    )

            case '4':
                print('Stopping the program.')
                break

            case _:
                print('Invalid option.')