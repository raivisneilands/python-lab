import sys
import lead_validator
import ai

def main():
    if (not sys.argv[1]):
        print('Input lead is required.')
        return
    
    lead = sys.argv[1]

    validated = lead_validator.validate(lead)
    
    if (not validated):
        print('Failed to validate lead. Exiting.')
        return

    response = ai.send_lead(lead)

    summary = response['lead_summary']
    problem = response['identified_problem']
    service = response['recommended_service']
    qualification = response['qualification']
    reason = response['reason']
    next_steps = response['suggested_next_steps']

    print('AI has successfully processed the lead and here are the results.')

    result = f"""
Summary of the lead: {summary}
Identified problem: {problem}
Suggested service: {service}
Qualification: {qualification}
Reason for the qualification: {reason}
    """

    print(result)
    
    print('Suggested actions')
    for index, step in enumerate(next_steps, start = 1):
        print(f'{index} - {step}')
    
if __name__ == '__main__':
    main()