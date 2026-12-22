import requests
import dotenv
import os
import logging

webhook_url = os.getenv('N8N_WEBHOOK_URL')
webhook_secret_key = os.getenv('WEBHOOK_SECRET_KEY')

def send_to_n8n(lead, ai_response, available_dates):
    if (not ai_response):
        logging.error('AI response was not provided for sending it to n8n workflow.')
        return False

    if (not webhook_url):
        logging.error("The URL for webhook does not exist.")
        return False

    if (not webhook_secret_key):
        logging.error("The key for webhook does not exist.")
        return False

    headers = {
        'security-auth': webhook_secret_key
    }

    payload = {
        'lead': lead,
        'ai_response': ai_response,
        "available_dates": [
            slot.isoformat()
            for slot in available_dates
        ]
    }

    try:
        response = requests.post(webhook_url, json=payload, headers=headers, timeout=(3, 30))
        response.raise_for_status()        
        
        logging.info(response.json())

    except ValueError:
        logging.warning('n8n response was not JSON: %s', response.text[:500])

    except requests.HTTPError as e:
        logging.error('n8n returned HTTP %s', e.response.status_code)
        return False
    
    except requests.RequestException as e:
        logging.error('Could not reach n8n: %s', type(e).__name__)
        return False

    return True