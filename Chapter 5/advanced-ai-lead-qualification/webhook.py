import requests
import dotenv
import os
from json import decoder

dotenv.load_dotenv()

webhook_url = "http://localhost:5678/webhook-test/c5afdfd7-dd94-4fe0-b988-898b231d690b"
webhook_secret_key = os.getenv('WEBHOOK_SECRET_KEY')

def send_to_n8n(lead, ai_response, available_dates):
    if (not ai_response):
        print('AI response was not provided for sending it to n8n workflow.')

    headers = {
        'security-auth': webhook_secret_key,
        'content-type': 'application/json'
    }

    payload = {
        'lead': lead,
        'ai_response': ai_response,
        'available_dates': available_dates
    }

    response = requests.post(webhook_url, json=payload, headers=headers)

    try:
        result = response.json()
        print(result)
        return
    except decoder.JSONDecodeError as e:
        print('Response was not a valid JSON response.')
        return