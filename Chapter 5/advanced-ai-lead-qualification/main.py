import sys
import os
import json
import validator
import ai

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

    ai.send_lead(lead_data)

if __name__ == '__main__':
    main()