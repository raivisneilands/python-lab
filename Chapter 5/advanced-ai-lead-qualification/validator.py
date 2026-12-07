import validators
import json

required_fields = ['customer', 'email', 'company', 'service', 'message']
defined_services = {
    "ai_customer_support_automation": "AI customer support automation",
    "email_processing_and_classification": "Email processing and classification",
    "business_workflow_automation": "Business workflow automation",
    "api_integrations": "API integrations",
    "custom_ai_assistants": "Custom AI assistants"
}

def validate_lead(lead):
    if (not lead):
        print('Lead was not provided for validator.')
        return

    stop = False

    for field in required_fields:
        try:
            if (field not in lead):
                print(f'Required field {field} is missing from the lead')
                stop = True

            if (not isinstance(lead[field], str)):
                print(f'Field {field} is not correct type. Must be string, but found {type(lead[field])}')
                stop = True

            if (isinstance(lead[field], str) and len(lead[field]) < 1):
                print(f'Value for field {field} is empty.')
                stop = True

        except KeyError:
            print('Required values were missing. Can not continue work.')
            return

    if (not validators.email(lead['email'])):
        print('Email was using invalid format.')
        stop = True

    service_match = False

    for service in defined_services:
        if(defined_services[service] == lead['service']):
            service_match = True

    if (not service_match):
        print(f'"{lead['service']}" was not found in predefined services.')
        stop = True

    try: 
        budget = lead['budget']
    except KeyError:
        budget = None

    if (budget and budget < 0):
        print('Budget must be a positive number.')
        stop = True

    return not stop


def validate_ai_response(ai_response):
    if (not ai_response):
        print('Please provide the AI response which needs to be validated.')
        return

    print(f'AI RESPONSE:\n{json.dumps(ai_response, indent=4)}\n')

    validated = True

    service_match = False
    for service in defined_services:
        if (ai_response['recommended_service'] == defined_services[service]):
            service_match = True

    if (not service_match):
        print('Recommended service was not among the defined services.')
        validated = False

    if (ai_response['service_fit'] not in ['good_fit', 'poor_fit', 'uncertain']):
        print('Service fit value was not in allowed values.')
        validated = False

    if (ai_response['qualification'] not in ['qualified', 'not_qualified', 'needs_review']):
        print(f'Returned qualification {ai_response['qualification']} was not in allowed list of qualifications: qualified, not qualified, needs review')
        validated = False

    if (not 0 <= ai_response['qualification_score'] <= 100):
        print('Qualification score was not in range from 0 - 100')
        validated = False

    return validated
    