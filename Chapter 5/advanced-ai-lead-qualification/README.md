### About the business
We are a small agency that helps other businesses automate repetitive processes using AI and software integrations.

We offer:
- AI customer support automation.
- Email processing and classification.
- Business workflow automation.
- API integrations.
- Custom AI assistants.

### Customer story
I'm the owner of FlowPilot Automation. We started our agency about a year ago, and things have been going quite well. We're getting more inquiries from businesses interested in our automation services.

However, we're starting to have a problem with handling all these inquiries.

At the moment, potential customers contact us through our website's contact form. They tell us their name, email address, company, what kind of service they're interested in and describe what they need.

The problem is that the quality of these inquiries varies significantly.

Some people have a very clear business problem and are ready to discuss a project. Others have only a vague idea of what they want. Some ask for services we don't even provide. And occasionally, we receive inquiries that aren't really business opportunities at all.

Currently, one of our employees reads every inquiry, tries to understand what the customer needs, decides whether it's worth pursuing and then forwards it to the appropriate person.

This takes quite a lot of time. We're a small team, and I'd rather have my employees spend more time talking to potential customers than manually reviewing every single inquiry.

I'd like to use AI to help us with this process.

Ideally, when someone submits our contact form, the system would understand what they're looking for, identify their needs and help us determine whether they're a good potential customer.

I'd also like our sales team to receive useful information about each inquiry, instead of just receiving the original message.

I don't know exactly what's technically possible, but I'd be interested in hearing what you can build.

That's my situation. What would you suggest?

### My suggested workflow
1. Intake lead as a JSON to simulate web form. Lead ID, submission ID gets assigned programmatically.
2. Validate the incoming lead:
    - Check if it is a valid JSON.
    - No fields are missing.
    - All fields have valid values (not empty and correct data type).
    - Email is in valid format.
    - Service is in the predefined services.
    - Budget is a positive value.
3. Prepare the lead for sending to AI: remove unneccessary fields.
4. Define the system prompt.
    - Define clear role, instructions, and constraints.
    - Specify when leads defined as qualified and when not.
    - Determine whether the lead falls under one of the defined services.
5. Using `pydantic` define structured output.
    - Since I will be using `pydantic` then I do not need to do basic validation (not empty, correct type) since that already is done by `pydantic`.
6. Stores the AI response in database, regardless of qualification.
7. Based on the resulted qualification:
    - If lead is not qualified, then program exits after letting user know that lead was not qualified.
    - If lead is qualified, then program automatically triggers a webhook, which then sends the follow-up email to the customer regarding the call or meeting with possible dates and times, which also could be stored, and used to select available dates. Additionally sales team gets informed about the inquiry.
        - The notifications will get tracked. When was it sent, to who was it sent, if it is sent, failed to sent.
        - When user accepts one of the dates, then the meeting or call gets registered in the database and business can see arranged meetings or calls.
        - If no dates are available for the customer then the customer can reject the offered dates, and propose preferred dates, which then system handles by checking if it is available or not. The available dates are determined by the business - e.g. Tuesdays 10 AM - 12 PM, 13 PM - 14 PM, and Thursdays 9 AM - 11 AM. And to avoid double booking, the dates will get checked twice - when offering the dates and when user is confirming the dates.
    - If lead is qualified as needing review, then the information gets sent to the user, who then either confirms the lead as qualified, or denies it. When user receives the lead and confirms or denies it, a record gets stored in database - who reviewed, which lead was reviewed, when was the lead reviewed, the made decision, and optional comments.
        - If confirmed then the same webhook gets triggered as mentioned previously. And also database gets updated. 
        - If denied, then program exits.
8. Prepare a simple CLI UI for user.
9. Code review.

To prevent duplicate leads, each lead will get assigned `uuid` id. And that will determine whether the lead already exists or not. And each lead also will have status, to check whether lead was fully processed or only partially and something went wrong.

### Tools
- Python: handling the incoming lead and sending it to AI. Triggering n8n webhooks on met criteria.
- OpenAI: handles the lead summarizing and qualifying.
- n8n: handles the customer emailing, sales team notifying, meeting/call scheduling.
- PostgreSQL: handles storing the analyzed leads, confirmed meetings/calls.

### Schemas & Specification
Defined services: 
```py
[
    'AI customer support automation', 
    'Email processing and classification', 
    'Business workflow automation',
    'API integrations',
    'Custom AI assistants'
]
```

Incoming lead schema:
```json
{
    "customer": "John Doe",
    "email": "johndoe@example.com",
    "company": "Company Name",
    "service": "
        AI customer support automation |
        Email processing and classification |
        Business workflow automation |
        API integrations |
        Custom AI assistants
    ",
    "message": "Example additional information about the required service",
    "budget": 5000.00,
    "timeline": "string",
    "current_process": "string"
}
```

AI response schema:
```json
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
```

System prompt:
```
You are an AI assistant responsible for analyzing and qualifying incoming business leads for FlowPilot Automation.

Here is the services this company provides:
[
    'AI customer support automation', 
    'Email processing and classification', 
    'Business workflow automation',
    'API integrations',
    'Custom AI assistants'
]

You will receive a JSON file with company name, required service, and the message. Example:
{
    "company": "string",
    "service": "string",
    "message": "string",
    "budget": int | None,
    "timeline": "string" | None,
    "current_process": "string" | None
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
```

Error handling:
- Configuration error: user receives notification, that program failed to connect to OpenAI because of potentially incorrect credentials.
- Connection error: user receives notification, that program failed to connect to OpenAI because the servers might temporary be down. Retry with exponential back off.
- Rate limit error: notify user that too many attempts have been made in short amount of time. Suggest that user should try again later.
- Timeout: retry a limited number of times.
- Server error (5xx): retry a limited number of times.
- Invalid request (400): display an appropriate error; don't retry unchanged request.
- Unexpected error: catch general exception and show user the details.
- Database error: log the failure and don't proceed as if the lead was saved
- n8n webhook failure: keep the notification pending and retry later
- Invalid AI output: validate with Pydantic; allow one correction attempt, then mark analysis as failed