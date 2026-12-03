import json

def prep_lead(lead):
    if (not lead):
        print('Lead was not provided. And it is required to prepare it.')
        return False

    with open(lead) as lead:
        lead_data = json.load(lead)

    prepared_lead = {
        'company': lead_data['company_name'],
        'message': lead_data['message']
    }

    return prepared_lead

def send_lead(lead):
    prepared_lead = prep_lead((lead))
    
    if (not prepared_lead):
        print('Failed to prepare lead.')
        return
