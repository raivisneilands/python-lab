import json
import os
import validators

required_fields = ['customer', 'email', 'company_name', 'message']

def validate(lead):
    success = True
    name, extension = os.path.splitext(lead)
    if (extension != '.json'):
        print('The lead should be a valid JSON formatted file.')
        return
    
    try:
        with open(lead) as file:
            reader = json.load(file)
        print(f'Successfully found the file: {name}\n')
        
    except FileNotFoundError:
        print('Entered file does not exist.')
        return

    except json.decoder.JSONDecodeError:
        print('Invalid JSON format')
        return

    for field in required_fields:
        if (field not in reader):
            print(f'{field} field is required.')
            success = False

    for field in reader:
        if (not isinstance(reader[field], str)):
            print(f'{field} has to be a valid string. Instead found: {type(reader[field])}')
            success = False

        if (len(str(reader[field])) == 0):
            print(f'Found empty value for field: {field}. Please enter a valid value.')
            success = False

    if (not validators.email(reader['email'])):
        print('Email was invalid format. Please enter valid email and try again.')
        success = False

    return success

def validate_ai_response(ai_response):
    if (not ai_response):
        print('Please provide the AI response which needs validating.')
        return

    required = ['lead_summary', 'identified_problem', 'recommended_service', 'qualification', 'reason', 'suggested_next_steps']
    success = True

    try:
        json_response = json.loads(ai_response)

    except json.JSONDecodeError as e:
        print(f'Failed to decode response to JSON: \n{e}')
        return

    missing_fields = []

    for field in required:
        if (field not in json_response):
            missing_fields.append(field)

    if (len(missing_fields) > 0):
        for field in missing_fields:
            print(f'Field {field} is missing.')
        success = False
        return

    for field in json_response:
        if (len(str(json_response[field])) < 1):
            print(f'Value for field {field} is empty.')
            success = False

    if (not isinstance(json_response['lead_summary'], str)):
        print('Lead summary field is not a string.')
        success = False
    if (not isinstance(json_response['identified_problem'], str)):
        print('Identified problem field is not a string.')
        success = False
    if (json_response['recommended_service'] not in ["task_automation", "software_integration", "ai_automation", None]):
        print('Recommended service field does not match defined services.')
        success = False
    if (json_response['qualification'] not in ["qualified", "not_qualified", "needs_review"]):
        print('Qualification field does not match defined qualification types.')
        success = False
    if (not isinstance(json_response['reason'], str)):
        print('Reason field is not a string.')
        success = False
    if (not isinstance(json_response['suggested_next_steps'], list)):
        print('Suggested next steps field is not a list.')
        success = False

    for step in json_response['suggested_next_steps']:
        if (not isinstance(step, str)):
            print(f'Suggested next step list contains non-string value: {step}')
            success = False

    return success