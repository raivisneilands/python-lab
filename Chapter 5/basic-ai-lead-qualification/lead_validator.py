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