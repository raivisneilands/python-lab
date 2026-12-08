import sys
import os
import json
import validator
import ai
import database
import uuid
import db_ops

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
    
if __name__ == '__main__':
    main()