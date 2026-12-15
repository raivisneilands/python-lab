import database
from database import DatabaseConnectionError
import logging
import sys

try:
    connection, cursor = database.connect()
except DatabaseConnectionError as e:
    logging.error(e)
    sys.exit(1)
except AttributeError as e:
    logging.error(e)
    sys.exit(1)
# finally:
#     database.disconnect(cursor, connection)

def insert_lead(lead_data):
    try:
        cursor.execute("""
            INSERT INTO leads VALUES
            (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (
            lead_data.get("id_lead"),
            lead_data.get("customer"),
            lead_data.get("company"),
            lead_data.get("service"),
            lead_data.get("message"),
            lead_data.get("budget"),
            lead_data.get("timeline"),
            lead_data.get("current_process"),
            lead_data.get("email"),
        ))

        connection.commit()
        return True
    except Exception as e:
        print(f'EXCEPTION WAS CAUGHT: {e}')
        return False

def insert_ai_response(ai_response):
    try:
        cursor.execute("""
            INSERT INTO ai_responses VALUES
            (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (
            ai_response.get("id_response"),
            ai_response.get("lead_summary"),
            ai_response.get("identified_problem"),
            ai_response.get("customer_selected_service"),
            ai_response.get("recommended_service"),
            ai_response.get("reason"),
            ai_response.get("service_fit"),
            ai_response.get("qualification_score"),
            ai_response.get("qualification"),
            ai_response.get("missing_information"),
            ai_response.get("follow_up_questions"),
            ai_response.get("suggested_next_steps"),
            ai_response.get("lead_id"),
        ))

        connection.commit()

        return True
    except Exception as e:
        print(f'EXCEPTION WAS CAUGHT: {e}')
        return False

def get_planned_appointments():
    try:
        cursor.execute("""
            SELECT * FROM appointments
            ORDER BY datetime ASC;
        """)

        appointments = cursor.fetchall()

        if (not appointments):
            print("No appointments were found.")

        return appointments
    
    except Exception as e:
        print(f'EXCEPTION WAS CAUGHT: {e}')
        return

def insert_lead_review(review):
    if (not review):
        print('Please provide the review which to store.')

    try:
        cursor.execute("""
            INSERT INTO lead_reviews VALUES
            (%s, %s, %s, %s, %s);
        """, (review['id_review'], review['lead_id'], review['reviewer'], review['decision'], review['comments']))

        connection.commit()

    except Exception as e:
        print(f'EXCEPTION WAS CAUGHT: {e}')
        return

def get_processed_leads():
    try:
        cursor.execute("""
            SELECT l.customer, l.company, l.service, a.lead_summary, a.identified_problem, a.qualification, a.qualification_score FROM leads l
            INNER JOIN ai_responses a
            ON a.lead_id = l.id_lead;
        """)

        leads = cursor.fetchall()

        if (not leads):
            return False

        return leads
    except Exception as e:
        print(f'EXCEPTION WAS CAUGHT: {e}')

def get_appointments():
    try:
        cursor.execute("""
            SELECT a.datetime, l.customer, l.company, l.email FROM appointments a
            JOIN leads l
            ON a.lead_id = l.id_lead;
        """)

        appointments = cursor.fetchall()

        if (not appointments):
            return False

        return appointments
    
    except Exception as e:
        print(f'EXCEPTION WAS CAUGHT: {e}')

def get_notifications():
    try:
        cursor.execute("""
            SELECT notification_type, recipient, status FROM notifications;
        """)

        notifications = cursor.fetchall()

        if (not notifications):
            return False

        return notifications
    
    except Exception as e:
        print(f'EXCEPTION WAS CAUGHT: {e}')