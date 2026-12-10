import sys
import os
import json
import validator
import ai
import database
import uuid
import db_ops
import webhook
import helpers

def main():
    try:
        input_lead = sys.argv[1]
        
    except IndexError:
        print('Lead is not provided. Please provide a valid path to lead file.')
        return

    name, ext = os.path.splitext(input_lead)

    if (ext != '.json'):
        print('File is not a JSON file.')
        return

    try:
        with open(input_lead) as file:
            lead_data = json.load(file)

    except FileNotFoundError:
        print('Provided file was not found.')
        return

    except json.JSONDecodeError:
        print('Lead was not in correct JSON format.')
        return

    validated = validator.validate_lead(lead_data)
    
    if (not validated):
        print('Validation failed. Stopping work.')
        return

    db_conn = database.connect()

    if (db_conn):
        connection = db_conn[0]
        cursor = db_conn[1]
    else:
        print('No connection was made to database. Exiting.')
        return

    lead_data['id_lead'] = f'lead-{str(uuid.uuid4())}'
    lead_inserted = db_ops.insert_lead(cursor, connection, lead_data)
    if (not lead_inserted):
        print('Failed to store the lead in database.')
        return

    ai_response = ai.send_lead(lead_data)
    ai_response['id_response'] = f'response-{str(uuid.uuid4())}'
    ai_response['lead_id'] = lead_data['id_lead']

    ai_response_inserted = db_ops.insert_ai_response(cursor, connection, ai_response)
    if (not ai_response_inserted):
        print('Failed to store the AI response in database.')
        return

    if (ai_response['qualification'] == 'not_qualified'):
        print("The lead was returned as not qualified. Stopping the program.")
        return

    if (ai_response['qualification'] == 'needs_review'):
        print(f'Human decision is required for following lead.')
        for item in lead_data:
            print(f"{item}: {lead_data[item]}")
        decision = input("Please confirm (y) or deny (n) this lead.")
        if (decision.lower() == 'n'):
            print('Lead was denied. Stopping program.')
            return

    available_dates = helpers.get_available_dates(cursor)

    webhook.send_to_n8n(lead_data, ai_response, available_dates)
    
if __name__ == '__main__':
    main()