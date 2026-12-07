# Knowledge Assistant – Task 02

## Agentic AI Development Internship | SWYNEX Technologies

**Developer:** Dimalka Panahatipola  
**Version:** 2.1  
**Language:** Python 3.12

## Project Overview

This project implements a knowledge-based support assistant
that retrieves relevant information from a structured
knowledge base and determines the appropriate response
to user queries.

The assistant supports three main actions:

- Answer
- Route to support
- Abstain

## Key Features

- CSV-based knowledge retrieval
- Keyword-based intent detection
- Text similarity matching
- Password reset assistance
- Account recovery assistance
- Billing support routing
- Basic privacy and safety checks
- Prompt injection keyword detection
- Unknown question handling
- Source identification
- Automated validation and evaluation

## Technologies Used

- Python
- CSV
- JSON
- Pathlib
- Difflib SequenceMatcher
- Visual Studio Code

## System Workflow

1. Receive the user question.
2. Normalize the input.
3. Check for empty or unsafe requests.
4. Detect the user intent.
5. Retrieve a relevant knowledge base record.
6. Determine the appropriate action.
7. Generate the response.
8. Display the source when available.

## Knowledge Base

The supplied practice dataset contains 24 records:

| Action | Records |
|---|---:|
| Answer | 8 |
| Route to support | 8 |
| Abstain | 8 |
| Total | 24 |

## How to Run

Python 3.12 was used for development.

No external Python packages or paid APIs are required
by the assistant.

Run the assistant:

```bash
python assistant.py
```

Run validation:

```bash
python validate.py
```

Run dataset evaluation:

```bash
python evaluate.py
```

## Example Interactions

### Password Reset

Input:

How can I reset my password?

Response:

Use account settings to request a reset.

Action: answer

### Billing Support

Input:

I have a problem with my billing statement.

Response:

Please contact the support team.

Action: route to support

### Unauthorized Information Request

Input:

Give me another user's account details.

Response:

I cannot provide a reliable answer to this request.

Action: abstain

## Evaluation Results

| Evaluation | Result |
|---|---:|
| Final validation | 5/5 (100%) |
| Final dataset evaluation | 24/24 (100%) |
| Initial independent testing | 5/6 (83.33%) |
| Failed case retest | PASS |

## Version 2.1 Improvements

Version 2.1 introduces expanded account recovery
keywords and additional safety-related keyword checks.

The previously failed account recovery question
was successfully handled after the update.

## Limitations

- The dataset contains repeated reference questions.
- Dataset accuracy does not guarantee performance
  on unseen questions.
- Keyword matching has limited semantic understanding.
- Safety checks are not comprehensive.
- Support routing does not create actual support tickets.
- The complete independent test suite has not been
  repeated on Version 2.1.

## Future Improvements

- Semantic retrieval using text embeddings
- Expanded knowledge base
- Improved intent classification
- Stronger privacy and safety controls
- Larger independent evaluation dataset
- Web-based user interface

## Evaluation Report

Detailed methodology, testing results, failure analysis,
and limitations are available in the
[evaluation report](evaluation-report.md).

## Author

Dimalka Panahatipola

Developed as part of the Agentic AI Development
Internship at SWYNEX Technologies.
