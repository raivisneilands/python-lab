import database
from database import DatabaseConnectionError
import logging
import sys
from psycopg2 import Error
import hashlib

try:
    connection, cursor = database.connect()
except DatabaseConnectionError as e:
    logging.error(e)
    sys.exit(1)
except AttributeError as e:
    logging.error(e)
    sys.exit(1)

def check_existing_lead(content_hash):
    try:
        cursor.execute("""
            SELECT * FROM leads
            WHERE content_hash = %s;
        """, (
            content_hash,
        ))

        existing_lead = cursor.fetchone()

        if (existing_lead):
            return True

        return False

    except Error as e:
        logging.exception(f'SELECT operation failed: {e}')
        connection.rollback()
        return False

def insert_lead(lead_data):
    content = lead_data.get("email").lower() + '-' + lead_data.get('message').lower()
    content_hash = hashlib.sha1(content.encode()).hexdigest()

    lead_exists = check_existing_lead(content_hash)

    if (lead_exists):
        print('Lead already exists.')
        return False
    
    try:
        cursor.execute("""
            INSERT INTO leads 
            (id_lead, customer, company, service, message, budget, timeline, current_process, email, content_hash)
            VALUES
            (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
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
            content_hash
        ))

        connection.commit()
        return True
    
    except Error as e:
        logging.exception(f'INSERT operation failed: {e}')
        connection.rollback()
        return False

def update_lead_status(lead_id, new_status):
    try:
        cursor.execute("""
            UPDATE leads
            SET status = %s
            WHERE id_lead = %s
        """, (
            new_status,
            lead_id
        ))

        connection.commit()
        return True
    
    except Error as e:
        logging.exception(f'UPDATE operation failed: {e}')
        connection.rollback()
        return False

def insert_ai_response(ai_response):
    try:
        cursor.execute("""
            INSERT INTO ai_responses 
            (id_response, lead_summary, identified_problem, customer_selected_service, recommended_service, reason, service_fit, qualification_score, qualification, missing_information, follow_up_questions, suggested_next_steps, lead_id, model, prompt_version, input_tokens, output_tokens)
            VALUES
            (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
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
            ai_response.get("model"),
            ai_response.get("prompt_version"),
            ai_response.get("input_tokens"),
            ai_response.get("output_tokens"),
        ))

        connection.commit()

        return True
    
    except Error as e:
        logging.exception(f'INSERT operation failed: {e}')
        connection.rollback()
        return False

def insert_lead_review(review):
    if (not review):
        logging.error('Please provide the review which to store.')
        return False

    try:
        cursor.execute("""
            INSERT INTO lead_reviews (id_review, lead_id, reviewer, decision, comments)
            VALUES
            (%s, %s, %s, %s, %s);
        """, (review['id_review'], review['lead_id'], review['reviewer'], review['decision'], review['comments']))

        connection.commit()

        return True

    except Error as e:
        logging.exception(f'INSERT operation failed: {e}')
        connection.rollback()
        return False

def get_processed_leads():
    try:
        cursor.execute("""
            SELECT l.customer, l.company, l.service, l.status, a.qualification, r.decision
            FROM leads l
            JOIN ai_responses a ON a.lead_id = l.id_lead
            LEFT JOIN lead_reviews r ON r.lead_id = l.id_lead
            ORDER BY l.created_at DESC;
        """)

        leads = cursor.fetchall()

        if (not leads):
            return False

        return leads
    except Error as e:
        logging.exception(f'SELECT operation failed: {e}')
        connection.rollback()
        return False

def get_appointments():
    try:
        cursor.execute("""
            SELECT a.datetime, l.customer, l.company, l.email FROM appointments a
            JOIN leads l
            ON a.lead_id = l.id_lead
            WHERE a.datetime >= now()
            ORDER BY datetime ASC;
        """)

        appointments = cursor.fetchall()

        if (not appointments):
            return False

        return appointments
    
    except Error as e:
        logging.exception(f'SELECT operation failed: {e}')
        connection.rollback()
        return False

def get_notifications():
    try:
        cursor.execute("""
            SELECT notification_type, recipient, status FROM notifications;
        """)

        notifications = cursor.fetchall()

        if (not notifications):
            return False

        return notifications
    
    except Error as e:
        logging.exception(f'SELECT operation failed: {e}')
        connection.rollback()
        return False