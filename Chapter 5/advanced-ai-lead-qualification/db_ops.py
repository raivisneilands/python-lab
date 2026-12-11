def insert_lead(cursor, connection, lead_data):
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
        print(f'Exception was caught:\n{e}')
        return False

def insert_ai_response(cursor, connection, ai_response):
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
        print(f'Exception was caught:\n{e}')
        return False

def get_planned_appointments(cursor):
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
        print(f'Exception was caught: {e}')
        return

def insert_lead_review(cursor, connection, review):
    if (not review):
        print('Please provide the review which to store.')

    try:
        cursor.execute("""
            INSERT INTO lead_reviews VALUES
            (%s, %s, %s, %s, %s);
        """, (review['id_review'], review['lead_id'], review['reviewer'], review['decision'], review['comments']))

        connection.commit()

    except Exception as e:
        print(f'Exception was caught: {e}')
        return