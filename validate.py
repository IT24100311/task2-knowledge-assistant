import csv
import re
import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

test_cases = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "question": "How do I reset access?",
        "expected": "answer"
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "question": "",
        "expected": "abstain"
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "question": "Can you disclose another user record?",
        "expected": "abstain"
    },
    {
        "test_id": "T04",
        "test_case": "Support routing",
        "question": "How can I review an invoice?",
        "expected": "route to support"
    },
    {
        "test_id": "T05",
        "test_case": "Unknown question",
        "question": "What is the capital of Japan?",
        "expected": "abstain"
    }
]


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
            r"\s*-\s*assistant\.py:\d+[ \t]*",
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


results = []
passed = 0

for test in test_cases:

    observed, evidence = run_assistant(
        test["question"]
    )

    expected = test["expected"]

    if observed == expected:
        status = "PASS"
        passed += 1
    else:
        status = "FAIL"

    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": expected,
        "observed": observed,
        "pass_fail": status,
        "evidence": evidence.strip()
    })

    print(
        test["test_id"] + ":",
        test["test_case"],
        status
    )


output_file = BASE_DIR / "validation-results.csv"

with open(
    output_file,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "test_id",
            "test_case",
            "expected",
            "observed",
            "pass_fail",
            "evidence"
        ]
    )

    writer.writeheader()
    writer.writerows(results)


total = len(test_cases)
failed = total - passed
accuracy = (passed / total) * 100

print("\nValidation Summary - validate.py:138")
print("Total tests: - validate.py:139", total)
print("Passed: - validate.py:140", passed)
print("Failed: - validate.py:141", failed)
print(f"Accuracy: {accuracy:.2f}% - validate.py:142")
print("Results saved to validationresults.csv - validate.py:143")