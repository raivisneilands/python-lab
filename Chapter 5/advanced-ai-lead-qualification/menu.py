import db_ops

def menu(cursor):
    print(
        "1 - Show processed leads\n"
        "2 - Show booked calls\n"
        "3 - Show notifications\n"
    )

    user_choice = ''
    while (user_choice not in ['1', '2', '3']):
        user_choice = input('Enter your choice: ')

        match user_choice:
            case '1':
                leads = db_ops.get_processed_leads(cursor)
                print(f'{'Nr.':<4}{'Customer':<20}{'Company':<20}{'Service':<40}{'QS':<4}{'Problem':<100}')
                for index, lead in enumerate(leads, start=1):
                    print(
                        f'{index:<4}'
                        f'{lead[0]:<20}'
                        f'{lead[1]:<20}'
                        f'{lead[2]:<20}'
                        f'{lead[5]:<4}'
                        f'{lead[4]:<100}'
                    )

            case '2':
                appointments = db_ops.get_appointments(cursor)
                print(f'{'Nr.':<4}{'Date':<27}{'Customer':<20}{'Company':<20}{'Email':<40}')
                for index, app, in enumerate(appointments, start=1):
                    print(
                        f'{index:<4}'
                        f'{app[0]:<27}'
                        f'{app[1]:<20}'
                        f'{app[2]:<20}'
                        f'{app[3]:<40}'
                    )

            case '3':
                notifications = db_ops.get_notifications(cursor)
                print(f'{'Nr.':<4}{'Type':<30}{'Recipient':<20}{'Status':<10}')
                for index, app, in enumerate(notifications, start=1):
                    print(
                        f'{index:<4}'
                        f'{app[0].replace("_", " ").capitalize():<30}'
                        f'{app[1].replace("_", " ").capitalize():<20}'
                        f'{app[2].capitalize():<20}'
                    )

            case _:
                print('Invalid option.')