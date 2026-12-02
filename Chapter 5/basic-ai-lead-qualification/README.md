### User request (AI-generated):

I own a small automation agency called FlowPilot Automation.

We help businesses automate repetitive tasks, integrate different software and use AI to improve their daily operations.

Recently, we've started receiving inquiries from potential customers through our website.

When someone contacts us, they usually provide their name, email address, company name and a message explaining what they're interested in.

The problem is that some messages are quite long, and it takes time to understand exactly what the person wants.

I'd like a simple tool that can read these inquiries and help me understand them more quickly.

Ideally, I would like it to:
- Summarize what the potential customer is looking for.
- Identify the main problem they want to solve.
- Determine which of our services might be relevant.
- Classify the inquiry as either a good potential opportunity or not a good fit.
- Suggest what we should do next.
I don't need anything complicated at this stage. I just want to provide the tool with an inquiry and receive a useful analysis.

I would still like to review the results myself before making any decisions.

That's all I have in mind.

### My suggested workflow:

1. Receive the inquiry via JSON to simulate website form.
2. Do basic validation.
    - Check if lead is a valid JSON file.
    - Check if no fields are missing.
    - Check if all fields have valid values. (not empty, correct types.)
3. Format the lead for sending to AI.
4. Prepare a system prompt for lead qualifying.
5. Define the structured output that AI should respond in.
6. Check if no errors were thrown. If an error occured, handle it.
    - AI API authentication errors.
    - Rate limit errors.
7. Validate the response.
    - Check if response format is JSON.
    - Check if no fields are missing.
    - Check if all fields have valid values. (not empty, correct types.)
    - Check if recommended service is in the defined services.
    - If validation fails, send back to AI and ask to resolve issues.
8. Prepare the response from user and return it. Return following:
    - Lead summary. And what problem needs solving.
    - Determined service from defined services. If match was not found, then return lead as needs review.
    - Suggested next steps.

### Tools for use.
- Python: handle incoming inquiries and prepared leads to AI.
- OpenAI: classify and qualify the incoming leads. 

### Schemas & Specification

#### Defined services:
```py
['task automation', 'software integration', 'AI automation']
```

#### Incoming JSON lead:
```json
{
    "customer": "John Doe",
    "email": "johndoe@example.com",
    "company_name": "Limited Cor.",
    "message": "Message with the problem to solve."
}
```

#### AI response format:
```json
{
  "lead_summary": "string",
  "identified_problem": "string",
  "recommended_service": "task_automation | software_integration | ai_automation",
  "qualification": "qualified | not_qualified | needs_review",
  "reason": "string",
  "suggested_next_steps": ["string"]
}
```

#### System prompt
```md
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
```

#### Error handling:
- Configuration error: Let the user know that API keys are incorrectly configured and exit the program.
- Rate limit error: Let the user know that it has made too many attempts. Retry with exponential backoff.