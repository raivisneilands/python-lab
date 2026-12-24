import pydantic
import openai
import dotenv
import os
import validator
import logging
from validator import AllowedServiceFit, AllowedQualifications, AIRecommendedServices
import json
import pathlib

dotenv.load_dotenv()

class LeadResponse(pydantic.BaseModel):
    lead_summary: str
    identified_problem: str
    recommended_service: AIRecommendedServices
    reason: str
    service_fit: AllowedServiceFit
    qualification: AllowedQualifications
    missing_information: list[str]
    follow_up_questions: list[str]
    suggested_next_steps: list[str]
    manipulation_detected: bool

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent
prompt_path = PROJECT_ROOT / "prompts" / "qualification_v1.md"
system_prompt = prompt_path.read_text(encoding="utf-8")

prompt = {
    'system_prompt': system_prompt,
    'prompt_version': 'v1'
}

def qualify_lead(lead):
    budget = lead.get('budget')
    timeline = lead.get('timeline')
    current_process = lead.get('current_process')

    prepared_lead = {
        "company": lead['company'],
        "service": lead['service'],
        "message": lead['message'],
        "budget": budget,
        "timeline": timeline,
        "current_process": current_process
    }

    if (not os.getenv('OPENAI_API_KEY')):
        logging.warning('OPENAI API KEY is not set in environment variables.')
        return

    client = openai.OpenAI(
        api_key=os.getenv('OPENAI_API_KEY'),
        timeout=30,
        max_retries=3
    )

    for attempt in (1,2):
        try:
            response = client.responses.parse(
                model = os.getenv('AI_MODEL_NAME'),
                instructions = system_prompt,
                input = json.dumps(prepared_lead, ensure_ascii=False),
                text_format=LeadResponse,
                temperature=0.1,
                max_output_tokens=600,
                store=False
            )

            if (response.output_parsed is None):
                logging.error("The AI failed to respond.")
                continue
        
            ai_response = response.output_parsed.model_dump()
            ai_response['customer_selected_service'] = prepared_lead.get('service')
            ai_response['model'] = response.model
            ai_response['prompt_version'] = prompt['prompt_version']
            ai_response['input_tokens'] = response.usage.input_tokens
            ai_response['output_tokens'] = response.usage.output_tokens

            validated = validator.validate_ai_response(ai_response)
                
            if (not validated):
                print('AI response failed the validation.')
                continue

            print(json.dumps(ai_response, indent=4))
            
            return ai_response

        except pydantic.ValidationError as e:
            logging.warning(f'Attempt {attempt} failed validation. Trying again.')
            return None
      

def send_lead(lead):
    try:
        ai_response = qualify_lead(lead)

        return ai_response

    except openai.APIConnectionError as e:
        print(f'Failed to connect to OpenAI:\n{e}')
        return
    
    except openai.AuthenticationError as e:
        print(f'Failed to authenticate user:\n{e}')
        return

    except openai.RateLimitError as e:
        print(f'Too many attempts have been made. Slow down. \n{e}')
        return

    except openai.BadRequestError as e:
        print(f'There was an issue with your request. Check if everything is in order and try again. \n{e}')
        return

    except openai.APIError as e:
        print(f'Error has occured:\n{e}')
        return

    except openai.OpenAIError as e:
        print(f'Error: {e}')
        return

    except Exception as e:
        print(f'Unexpected error occured: {e}')
        return