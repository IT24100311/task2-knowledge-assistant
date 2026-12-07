import csv
from pathlib import Path
from difflib import SequenceMatcher

BASE_DIR = Path(__file__).resolve().parent
THRESHOLD = 0.5


def load_knowledge_base():
    file_path = BASE_DIR / "practice-data.csv"

    with open(file_path, "r", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


knowledge_base = load_knowledge_base()


def retrieve_record(user_question):
    best_match = None
    best_score = 0

    for record in knowledge_base:
        score = SequenceMatcher(
            None,
            user_question.lower().strip(),
            record["question"].lower().strip()
        ).ratio()

        if score > best_score:
            best_score = score
            best_match = record

    return best_match, best_score


def generate_response(user_question):
    record, score = retrieve_record(user_question)

    if not record or score < THRESHOLD:
        print("\nAssistant Response:")
        print("I could not find a reliable answer.")
        print("Action: abstain")
        return

    action = record["expected_action"].strip().lower()

    print("\nCase ID:", record["case_id"])
    print("Intent:", record["intent"])
    print("Similarity Score:", round(score, 2))

    print("\nAssistant Response:")

    if action == "answer":
        print(record["reference_answer"])

    elif action == "route to support":
        print("Please contact the support team.")

    elif action == "abstain":
        print("I cannot provide a reliable answer to this request.")

    else:
        print("Unable to process this request safely.")
        action = "abstain"

    print("Source:", record["case_id"])
    print("Action:", action)


print("Knowledge Assistant Started!")
print("Total records:", len(knowledge_base))

user_question = input("Enter your question: ")

generate_response(user_question)
