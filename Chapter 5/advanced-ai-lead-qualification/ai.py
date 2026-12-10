import pydantic
import openai
import dotenv
import os
import validator

dotenv.load_dotenv()

class LeadResponse(pydantic.BaseModel):
    lead_summary: str
    identified_problem: str
    customer_selected_service: str
    recommended_service: str
    reason: str
    service_fit: str
    qualification_score: int
    qualification: str
    missing_information: list[str]
    follow_up_questions: list[str]
    suggested_next_steps: list[str]

system_prompt = """
You are an AI assistant responsible for analyzing and qualifying incoming business leads for FlowPilot Automation.

Here is the services this company provides:
[
    'AI customer support automation', 
    'Email processing and classification', 
    'Business workflow automation',
    'API integrations',
    'Custom AI assistants'
]

You will receive a JSON file with company name, required service, message, also optional fields are budget, timeline, anc current_process. Example:
{
    "company": "string",
    "service": "string",
    "message": "string",
    "budget": int,
    "timeline": "string",
    "current_process": "string"
}

For each incoming lead:
- Summarize the customer's inquiry.
- Identify the main business problem they want to solve.
- Determine whether the received service can be matched to defined services.
- Recommend the most suitable service.
- Identify the missing information from the lead.
- Calculate the qualification score based on these rules:
    - Service fit - max 30
    - Problem clarity and business impact - max 20
    - Budget compatibility - max 20
    - Implementation timeline - max 15
    - Decision-making authority - max 15
    - Total - max 100
    - 70–100: potentially qualified.
    - 40–69: needs review.
    - 0–39: potentially not qualified.
    - These thresholds must be combined with explicit decision rules:
        - Clearly unrelated business problem: not qualified.
        - Strong service fit and sufficient qualification information: potentially qualified.
        - Insufficient information to make a reliable decision: needs review.
        - Missing budget, timeline, or decision-maker information alone: not an automatic rejection.
- Suggest relevant questions for follow-up.
- Suggest practical next steps.

The customer's selected service and the AI-recommended service must remain separate.
A mismatch between them should be explained, not automatically treated as a rejected lead.

Qualification rules
- qualified: The customer describes a relevant business problem that the company can actually solve with defined services.
- not_qualified: the inquiry is clearly unrelated to the company's services.
- needs_review: The information is insufficient, ambiguous, or the appropriate service cannot be determined.

Important constraints
- Do not invent customer information, budgets, requirements, or business facts.
- Distinguish explicitly stated information from assumptions.
- If the message is vague or insufficient, classify as needs_review.
- Do not automatically classify a lead as qualified simply because the customer expresses interest.

Output requirements
- Return only the structured JSON response matching the required schema.
- Do not include Markdown, explanations outside the JSON, or additional fields.

Example of valid JSON response
{
    "lead_summary": "string",
    "identified_problem": "string",
    "customer_selected_service": "string",
    "recommended_service": "string",
    "reason": "string",
    "service_fit": "good_fit | poor_fit | uncertain",
    "qualification_score": 0 - 100,
    "qualification": "qualified | not_qualified | needs_review",
    "missing_information": ["string"],
    "follow_up_questions": ["string"],
    "suggested_next_steps": ["string"],
}
"""

def connect_send_request(lead):
    try:
        budget = lead['budget']
    except KeyError:
        budget = None

    try:
        timeline = lead['timeline']
    except KeyError:
        timeline = None

    try:
        current_process = lead['current_process']
    except KeyError:
        current_process = None

    prepared_lead = {
        "company": lead['company'],
        "service": lead['service'],
        "message": lead['message'],
        "budget": budget,
        "timeline": timeline,
        "current_process": current_process
    }

    client = openai.OpenAI(
        api_key=os.getenv('OPENAI_API_KEY')
    )

    response = client.responses.parse(
        model = "gpt-4o-mini",
        instructions = system_prompt,
        input = str(prepared_lead),
        text_format=LeadResponse
    )

    ai_response = response.output_parsed.model_dump()

    validated = validator.validate_ai_response(ai_response)
        
    if (not validated):
        print('AI response failed the validation.')
        return
    
    return ai_response

def send_lead(lead):
    try:
        ai_response = connect_send_request(lead)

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

    except openai.APITimeoutError as e:
        print(f'OpenAI servers took too long to respond. Trying again...')
        for index, key in enumerate(range(2), start=2):
            try:
                print(f'Attempt - {index}')
                ai_response = connect_send_request(lead)
                return ai_response
            except openai.APITimeoutError as e:
                if (index == 3):
                    print(f'OpenAI servers took too long to respond.')

    except openai.InternalServerError as e:
        print("Internal server error occured. Trying again.")
        for index, key in enumerate(range(2), start=2):
            try:
                print(f'Attempt - {index}')
                ai_response = connect_send_request(lead)
                return ai_response
            except openai.InternalServerError as e:
                if (index == 3):
                    print(f'Internal server error occured.')

    except openai.BadRequestError as e:
        print('There was an issue with your request. Check if everything is in order and try again.')

    except openai.APIError as e:
        print(f'Error has occured:\n{e}')
        return