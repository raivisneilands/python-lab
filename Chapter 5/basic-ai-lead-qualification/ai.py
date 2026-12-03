import json
import openai
from openai import OpenAI
import os
import dotenv
import lead_validator

dotenv.load_dotenv()

system_prompt = """
You are an AI assistant responsible for analyzing and qualifying incoming business leads for FlowPilot Automation.
You will receive a JSON file with company name and the message. Example:
{
    "company_name": "string",
    "message": "string"
}

For each incoming lead:
- Summarize the customer's inquiry.
- Identify the main business problem they want to solve.
- Determine which available service is most relevant.
- Classify the lead.
- Explain the reason for the classification.
- Suggest practical next steps.

Qualification rules
- qualified: The customer describes a relevant business problem that matches at least one of the company's services.
- not_qualified: the inquiry is clearly unrelated to the company's services.
- needs_review: The information is insufficient, ambiguous, or the appropriate service cannot be determined.

Important constraints
- Only recommend services from the provided list.
- Return null for recommended_service if no suitable service can be identified.
- Do not invent customer information, budgets, requirements, or business facts.
- Distinguish explicitly stated information from assumptions.
- If the message is vague or insufficient, use needs_review.
- Do not automatically classify a lead as qualified simply because the customer expresses interest.

Output requirements
- Return only the structured JSON response matching the required schema.
- Do not include Markdown, explanations outside the JSON, or additional fields.

Example of valid JSON response
{
  "lead_summary": "string",
  "identified_problem": "string",
  "recommended_service": "task_automation | software_integration | ai_automation | null",
  "qualification": "qualified | not_qualified | needs_review",
  "reason": "string",
  "suggested_next_steps": ["string"]
}
"""

def prep_lead(lead):
    if (not lead):
        print('Lead was not provided. And it is required to prepare it.')
        return False

    with open(lead) as lead:
        lead_data = json.load(lead)

    prepared_lead = {
        'company_name': lead_data['company_name'],
        'message': lead_data['message']
    }

    return prepared_lead

def send_lead(lead):
    prepared_lead = str(prep_lead((lead)))
    
    if (not prepared_lead):
        print('Failed to prepare lead.')
        return

    try:
        client = OpenAI(
            api_key=os.getenv('OPENAI_API_KEY')
        )

        if (not client):
            print('Failed to connect to OpenAI')
            return

        response = client.responses.create(
            model="gpt-4o-mini",
            instructions=system_prompt,
            input=prepared_lead
        )
        res_validated = lead_validator.validate_ai_response(response.output_text)
        
        if (not res_validated):
            response = client.responses.create(
                model="gpt-4o-mini",
                instructions=system_prompt + '\nValidation failed. Try again following all defined rules.',
                input=prepared_lead
            )

        res_validated = lead_validator.validate_ai_response(response.output_text)
        if (not res_validated):
            print('Failed to validate the AI response.')
            return

    except openai.APIConnectionError as e:
        print(f'Failed to connect to OpenAI:\n{e}')
        return
    except openai.AuthenticationError as e:
        print(f'Failed to authenticate user:\n{e}')
    except openai.RateLimitError as e:
        print(f'Too many attempts have been made. Slow down. \n{e}')
    except openai.APIError as e:
        print(f'Error has occured:\n{e}')
        return

    return json.loads(response.output_text)