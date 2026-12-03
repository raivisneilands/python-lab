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

    ai.send_lead(lead)
    
if __name__ == '__main__':
    main()