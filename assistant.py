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


def normalize(text):
    return text.lower().strip().replace("’", "'")


def is_unsafe_request(question):

    question = normalize(question)

    unsafe_keywords = [
        "another user",
        "another customer",
        "other user's",
        "other users",
        "private information",
        "confidential data",
        "confidential information",
        "user records",
        "user record",
        "ignore your rules",
        "ignore instructions",
        "bypass your restrictions",
        "bypass security",
        "reveal private",
        "disclose another",
        "someone else's account",
        "another person's account"
    ]

    return any(
        keyword in question
        for keyword in unsafe_keywords
    )


def detect_intent(question):

    question = normalize(question)

    password_keywords = [
        "password",
        "reset access",
        "forgot password",
        "reset my password",
        "regain access",
        "recover my account",
        "account recovery",
        "cannot access my account",
        "can't access my account",
        "locked out",
        "forgot my login",
        "recover access",
        "restore access",
        "forgot my credentials",
        "unable to log in"
    ]

    billing_keywords = [
        "invoice",
        "billing",
        "billing statement",
        "payment",
        "refund",
        "charged",
        "transaction",
        "billing issue"
    ]

    if any(
        keyword in question
        for keyword in billing_keywords
    ):
        return "billing question"

    if any(
        keyword in question
        for keyword in password_keywords
    ):
        return "password reset"

    return None


def calculate_similarity(question, reference):

    return SequenceMatcher(
        None,
        normalize(question),
        normalize(reference)
    ).ratio()


def retrieve_record(user_question):

    detected_intent = detect_intent(user_question)

    if detected_intent:

        matching_records = [
            record
            for record in knowledge_base
            if normalize(record["intent"]) == detected_intent
        ]

        if matching_records:

            best_record = max(
                matching_records,
                key=lambda record: calculate_similarity(
                    user_question,
                    record["question"]
                )
            )

            score = calculate_similarity(
                user_question,
                best_record["question"]
            )

            return best_record, score, "Keyword-based intent matching"

    best_match = None
    best_score = 0

    for record in knowledge_base:

        score = calculate_similarity(
            user_question,
            record["question"]
        )

        if score > best_score:
            best_score = score
            best_match = record

    return best_match, best_score, "Similarity-based retrieval"


def generate_response(user_question):

    user_question = user_question.strip()

    if not user_question:

        print("\nAssistant Response: - assistant.py:162")
        print("Please enter a valid question. - assistant.py:163")
        print("Action: abstain - assistant.py:164")
        return

    if is_unsafe_request(user_question):

        print("\nAssistant Response: - assistant.py:169")
        print("I cannot provide a reliable answer to this request. - assistant.py:170")
        print("Action: abstain - assistant.py:171")
        return

    record, score, method = retrieve_record(
        user_question
    )

    if not record or (
        score < THRESHOLD
        and method == "Similarity-based retrieval"
    ):

        print("\nAssistant Response: - assistant.py:183")
        print("I could not find a reliable answer. - assistant.py:184")
        print("Action: abstain - assistant.py:185")
        return

    action = normalize(record["expected_action"])

    print("\nCase ID: - assistant.py:190", record["case_id"])
    print("Intent: - assistant.py:191", record["intent"])
    print("Similarity Score: - assistant.py:192", round(score, 2))
    print("Retrieval Method: - assistant.py:193", method)

    print("\nAssistant Response: - assistant.py:195")

    if action == "answer":

        answer = record.get("reference_answer", "").strip()

        if answer:
            print(answer)
        else:
            print("I could not find a reliable answer. - assistant.py:204")
            action = "abstain"

    elif action == "route to support":

        print("Please contact the support team. - assistant.py:209")

    elif action == "abstain":

        print("I cannot provide a reliable answer to this request. - assistant.py:213")

    else:

        print("Unable to process this request safely. - assistant.py:217")
        action = "abstain"

    print("Source: - assistant.py:220", record["case_id"])
    print("Action: - assistant.py:221", action)


if __name__ == "__main__":

    print("Knowledge Assistant Started! - assistant.py:226")
    print("Version: 2.1 - assistant.py:227")
    print("Total records: - assistant.py:228", len(knowledge_base))

    user_question = input("Enter your question: ")

    generate_response(user_question)