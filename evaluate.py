import csv
import re
import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "practice-data.csv"
OUTPUT_FILE = BASE_DIR / "evaluation-results.csv"


def load_dataset():
    with open(DATA_FILE, "r", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def run_assistant(question):
    try:
        result = subprocess.run(
            [sys.executable, str(BASE_DIR / "assistant.py")],
            input=question + "\n",
            capture_output=True,
            text=True,
            cwd=BASE_DIR,
            timeout=30
        )

        output = result.stdout

        if result.returncode != 0:
            return "execution error", output + result.stderr

        clean_output = re.sub(
            r"[ \t]*-[ \t]*assistant\.py:\d+[ \t]*",
            " ",
            output
        )

        for line in reversed(clean_output.splitlines()):
            if line.strip().lower().startswith("action:"):
                action = line.split(":", 1)[1]
                return action.strip().lower(), output

        return "no action found", output

    except Exception as error:
        return "execution error", str(error)


dataset = load_dataset()

results = []
passed = 0

for record in dataset:

    case_id = record["case_id"]
    question = record["question"]
    intent = record["intent"]

    expected = record["expected_action"].strip().lower()

    observed, evidence = run_assistant(question)

    if observed == expected:
        status = "PASS"
        passed += 1
    else:
        status = "FAIL"

    results.append({
        "case_id": case_id,
        "intent": intent,
        "question": question,
        "expected": expected,
        "observed": observed,
        "pass_fail": status,
        "evidence": evidence.strip()
    })

    print(f"{case_id}: {status} - evaluate.py:82")


with open(
    OUTPUT_FILE,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "case_id",
            "intent",
            "question",
            "expected",
            "observed",
            "pass_fail",
            "evidence"
        ]
    )

    writer.writeheader()
    writer.writerows(results)


total = len(dataset)
failed = total - passed
accuracy = (passed / total) * 100 if total else 0

print("\nEvaluation Summary - evaluate.py:113")
print("Total cases: - evaluate.py:114", total)
print("Passed: - evaluate.py:115", passed)
print("Failed: - evaluate.py:116", failed)
print(f"Accuracy: {accuracy:.2f}% - evaluate.py:117")
print("Results saved to evaluationresults.csv - evaluate.py:118")