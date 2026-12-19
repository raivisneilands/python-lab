import validators
from typing import Literal, get_args
import logging

required_fields = ['customer', 'email', 'company', 'service', 'message']
customer_services = [
    "AI customer support automation",
    "Email processing and classification",
    "Business workflow automation",
    "API integrations",
    "Custom AI assistants"
]
AIRecommendedServices = Literal[
    "AI customer support automation",
    "Email processing and classification",
    "Business workflow automation",
    "API integrations",
    "Custom AI assistants",
    "none"
]
AllowedQualifications = Literal['qualified', 'not_qualified', 'needs_review']
AllowedServiceFit = Literal['good_fit', 'poor_fit', 'uncertain']


def normalize_lead(lead):
    email = lead.get('email')
    if (email and isinstance(email, str)):
        lead['email'] = email.lower()
    
    for field in lead:
        if (isinstance(lead[field], str)):
            lead[field] = lead[field].strip()
    
    return lead
    
def validate_lead(lead):
    if (not lead):
        print('Lead was not provided for validator.')
        return

    if (not isinstance(lead, dict)):
        print('Lead was not a valid dict object.')
        return
    
    issues = []

    for field in required_fields:
        if (field not in lead):
            issues.append(f'Required field {field} is missing from the lead')
            continue

        if (not isinstance(lead[field], str)):
            issues.append(f'Field {field} is not correct type. Must be string, but found {type(lead[field])}')

        if (isinstance(lead[field], str) and len(lead[field]) < 1):
            issues.append(f'Value for field {field} is empty.')

        if (field != 'message' and isinstance(lead[field], str) and len(lead[field]) > 255):
            issues.append(f'Value was too long for {field} field.')

    if (isinstance(lead.get('email'), str)):
        if (not validators.email(lead['email'])):
            issues.append('Email was using invalid format.')

    if (lead.get('service')):
        service_match = False
        for service in customer_services:
            if(service == lead['service']):
                service_match = True

        if (not service_match):
            issues.append(f'"{lead['service']}" was not found in predefined services.')

    message = lead.get('message')
    if (message and isinstance(message, str) and len(message) > 2000):
        issues.append("Message exceeds the maximum of 2000 characters")

    budget = lead.get('budget')

    if budget is not None:
        if isinstance(budget, bool) or not isinstance(budget, int):
            issues.append('Budget must be a number.')
        elif budget <= 0:
            issues.append('Budget must be a positive number.')
        elif budget > 2_000_000_000:
            issues.append('Budget is too large.')

    timeline = lead.get('timeline')
    if (timeline is not None):
        if (not isinstance(timeline, str)):
            issues.append(f'Field timeline is not a string.')

        if (isinstance(timeline, str) and len(timeline) > 2000):
            issues.append('Timeline exceeds the maximum 2000 characters.')

    current_process = lead.get('current_process')
    if (current_process is not None):
        if (not isinstance(current_process, str)):
            issues.append(f'Field current_process is not a string.')

        if (isinstance(current_process, str) and len(current_process) > 2000):
            issues.append('current_process exceeds the maximum 2000 characters.')

    if (issues):
        print('Issues were found.')
        for issue in issues:
            print(issue)
        return False

    return True


def validate_ai_response(ai_response):
    if (not ai_response):
        print('Please provide the AI response which needs to be validated.')
        return

    validated = True

    service_match = False
    for service in list(get_args(AIRecommendedServices)):
        if (ai_response['recommended_service'] == service):
            service_match = True

    if (not service_match):
        print('Recommended service was not among the defined services.')
        validated = False

    if (ai_response['service_fit'] not in list(get_args(AllowedServiceFit))):
        print('Service fit value was not in allowed values.')
        validated = False

    if (ai_response['qualification'] not in list(get_args(AllowedQualifications))):
        print(f'Returned qualification {ai_response['qualification']} was not in allowed list of qualifications: qualified, not qualified, needs review')
        validated = False

    service_fit = ai_response.get('service_fit')
    qualification = ai_response.get('qualification')

    if (service_fit == 'poor_fit' and qualification == 'qualified'):
        ai_response['qualification'] = 'needs_review'
        ai_response['reason'] = ai_response.get('reason') + ' Was changed to needs_review because of conflicting qualification and service_fit results.'

    if ai_response['manipulation_detected'] and ai_response['qualification'] != 'needs_review':
        ai_response['qualification'] = 'needs_review'
        ai_response['reason'] += ' Changed to needs_review: possible manipulation attempt.'
        logging.warning('Manipulation flag forced needs_review')
    
    return validated
    