import sys
import os
import json
import uuid
import logging
import argparse
import validator
import ai
import db_ops
import webhook
import helpers
import menu


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def process_lead(lead_data):
    lead_data["id_lead"] = str(uuid.uuid4())
    lead_data["status"] = "received"

    if not db_ops.insert_lead(lead_data):
        logging.error(
            "Lead insertion failed or lead already exists."
        )
        return None

    lead_id = lead_data["id_lead"]

    if not db_ops.update_lead_status(lead_id, "received"):
        logging.error("Could not update lead status.")
        return None

    try:
        ai_response = ai.send_lead(lead_data)

    except Exception:
        logging.exception("AI analysis failed.")
        db_ops.update_lead_status(lead_id, "analysis_failed")
        return None

    if not ai_response:
        logging.error("AI response was missing.")
        db_ops.update_lead_status(lead_id, "analysis_failed")
        return None

    ai_response["id_response"] = str(uuid.uuid4())
    ai_response["lead_id"] = lead_id

    if not db_ops.insert_ai_response(ai_response):
        logging.error("Failed to store AI response.")
        db_ops.update_lead_status(lead_id, "analysis_failed")
        return None

    qualification = ai_response.get("qualification")

    if qualification == "qualified":

        db_ops.update_lead_status(
            lead_id, "notification_pending"
        )

        available_dates = helpers.get_available_dates()

        logging.info("Lead qualified. Sending to n8n.")

        success = webhook.send_to_n8n(
            lead_data,
            ai_response,
            available_dates
        )

        if success:
            db_ops.update_lead_status(lead_id, "notified")
            logging.info("Email sent.")
        else:
            db_ops.update_lead_status(
                lead_id, "notification_pending"
            )
            logging.error("Email notification failed.")

        return {
            "lead_data": lead_data,
            "ai_response": ai_response,
            "success": success
        }

    elif qualification == "not_qualified":

        db_ops.update_lead_status(lead_id, "denied")

        logging.info("Lead was not qualified.")

        return {
            "lead_data": lead_data,
            "ai_response": ai_response,
            "success": True
        }

    elif qualification == "needs_review":

        db_ops.update_lead_status(lead_id, "awaiting_review")

        logging.info("Lead requires human review.")

        return {
            "lead_data": lead_data,
            "ai_response": ai_response,
            "success": True
        }

    else:
        logging.error(
            "Unknown qualification: %s", qualification
        )

        db_ops.update_lead_status(lead_id, "analysis_failed")
        return None


def run_review(lead_data, ai_response):
    lead_id = lead_data["id_lead"]

    print("\nLEAD FOR REVIEWING")

    for key, value in lead_data.items():
        print(f"{key}: {value}")

    print("\nAI ANALYSIS")

    print("Summary:", ai_response.get("lead_summary"))
    print("Reason:", ai_response.get("reason"))
    print("Service fit:", ai_response.get("service_fit"))
    print(
        "Missing information:",
        ai_response.get("missing_information")
    )
    print(
        "Follow-up questions:",
        ai_response.get("follow_up_questions")
    )
    print(
        "Suggested next steps:",
        ai_response.get("suggested_next_steps")
    )

    reviewer = input("\nEnter your full name: ").strip()

    if not reviewer:
        logging.error("Reviewer name cannot be empty.")
        return False

    while True:
        decision = input(
            "Confirm (y) or deny (n): "
        ).strip().lower()

        if decision in ("y", "n"):
            break

        print("Invalid option. Try again.")

    comments = input("Comments (optional): ").strip()

    made_decision = (
        "confirmed" if decision == "y" else "denied"
    )

    review = {
        "id_review": str(uuid.uuid4()),
        "lead_id": lead_id,
        "reviewer": reviewer,
        "decision": made_decision,
        "comments": comments
    }

    if not db_ops.insert_lead_review(review):
        logging.error("Failed to save human review.")
        return False

    if made_decision == "denied":

        if not db_ops.update_lead_status(lead_id, "denied"):
            logging.error("Could not update lead status.")
            return False

        logging.info("Lead denied by reviewer.")
        return True

    if not db_ops.update_lead_status(
        lead_id, "notification_pending"
    ):
        logging.error("Could not update lead status.")
        return False

    available_dates = helpers.get_available_dates()

    logging.info("Lead confirmed. Sending to n8n.")

    success = webhook.send_to_n8n(
        lead_data,
        ai_response,
        available_dates
    )

    if success:
        db_ops.update_lead_status(lead_id, "notified")
        logging.info("Email sent.")
        return True

    db_ops.update_lead_status(
        lead_id, "notification_pending"
    )

    logging.error("Notification failed. Lead remains pending.")
    return False


def load_lead(filepath):
    if not filepath.lower().endswith(".json"):
        raise ValueError("File must be a JSON file.")

    with open(filepath, "r", encoding="utf-8") as file:
        lead_data = json.load(file)

    if not isinstance(lead_data, dict):
        raise ValueError("Lead JSON must contain an object.")

    lead_data = validator.normalize_lead(lead_data)

    if not validator.validate_lead(lead_data):
        raise ValueError("Lead validation failed.")

    return lead_data


def main():
    parser = argparse.ArgumentParser(
        description="Lead processing system"
    )

    parser.add_argument(
        "lead_file",
        nargs="?",
        help="Path to lead JSON file"
    )

    args = parser.parse_args()

    try:

        if args.lead_file:

            if not os.path.isfile(args.lead_file):
                raise FileNotFoundError(
                    "Provided lead file was not found."
                )

            lead_data = load_lead(args.lead_file)

            result = process_lead(lead_data)

            if not result:
                sys.exit(1)

            if (
                result["ai_response"].get("qualification")
                == "needs_review"
            ):
                if not run_review(
                    result["lead_data"],
                    result["ai_response"]
                ):
                    sys.exit(1)

            elif not result["success"]:
                sys.exit(1)

        else:

            while True:
                print("\n1 - Process lead")
                print("2 - Enter menu")

                choice = input("Your choice: ").strip()

                match choice:

                    case "1":
                        print(
                            "Please provide a lead file "
                            "as a command-line argument."
                        )

                    case "2":
                        menu.menu()
                        break

                    case _:
                        print("Invalid choice.")

    except KeyboardInterrupt:
        logging.warning("Program interrupted by user.")
        sys.exit(130)

    except Exception:
        logging.exception("Unexpected error occurred.")
        sys.exit(1)

    finally:
        try:
            if db_ops.connection is not None:
                db_ops.connection.close()

        except Exception:
            logging.exception("Failed to close database connection.")


if __name__ == "__main__":
    main()
