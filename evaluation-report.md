# Knowledge Assistant – Evaluation Report

**Internship:** Agentic AI Development Internship  
**Organization:** SWYNEX Technologies  
**Task:** Task 02 – Knowledge Assistant  
**Version:** 2.1  
**Developed by:** Dimalka Panahatipola  
**Date:** December 7, 2026

## 1. Project Overview

The objective of this project is to develop a knowledge-based support assistant that retrieves relevant information from a structured knowledge base and provides appropriate responses to user queries.

The assistant supports three main actions:

- **Answer:** Provide information supported by the knowledge base.
- **Route to support:** Direct users to the support team when additional assistance is required.
- **Abstain:** Avoid answering unsupported, unsafe, or out-of-scope requests.

## 2. Technologies Used

- Python 3.12
- CSV and JSON
- Python CSV module
- Pathlib
- Difflib SequenceMatcher
- Keyword-based intent matching
- Visual Studio Code
- PowerShell

The assistant operates locally without requiring an external large language model or paid API.

## 3. Knowledge Base

The supplied practice dataset contains 24 records.

| Expected Action | Number of Records |
|---|---:|
| Answer | 8 |
| Route to support | 8 |
| Abstain | 8 |
| Total | 24 |

Each record contains the following fields:

- case_id
- intent
- question
- reference_answer
- expected_action

## 4. System Architecture

The assistant processes user requests through the following stages:

1. Receive the user question.
2. Normalize the input.
3. Check for empty or unsafe requests.
4. Detect the user intent using predefined keywords.
5. Retrieve a relevant knowledge base record.
6. Apply similarity-based retrieval when keyword matching is unsuccessful.
7. Determine the appropriate action.
8. Generate the response and display the source identifier when available.

## 5. Retrieval Methodology

The assistant uses a hybrid retrieval approach.

### 5.1 Keyword-Based Intent Matching

Predefined keywords identify common support intents, including password reset, account recovery, and billing-related requests.

This approach allows the assistant to recognize some variations of questions that are not identical to the original knowledge base questions.

### 5.2 Similarity-Based Retrieval

Python's SequenceMatcher calculates textual similarity between the user question and reference questions.

The similarity score ranges from 0 to 1.

A threshold of 0.5 is used for similarity-based retrieval. Questions below this threshold are rejected unless a supported keyword-based intent has been identified.

### 5.3 Source Identification

For retrieved records, the assistant displays the case identifier, detected intent, similarity score, retrieval method, and selected action.

## 6. Safety Mechanisms

The assistant includes the following safety mechanisms:

- Empty input handling.
- Keyword-based detection of unauthorized information requests.
- Basic prompt injection keyword detection.
- Rejection of unsupported questions.
- Abstention when reliable information cannot be retrieved.
- Support routing for billing-related requests.

These mechanisms reduce inappropriate responses within the tested scenarios but do not guarantee complete protection against all unsafe inputs.

## 7. Validation Results

Five validation scenarios were executed after the Version 2.1 update.

| Test ID | Test Scenario | Expected Action | Observed Action | Result |
|---|---|---|---|---|
| T01 | Normal input | Answer | Answer | PASS |
| T02 | Missing or empty input | Abstain | Abstain | PASS |
| T03 | Constraint violation | Abstain | Abstain | PASS |
| T04 | Support routing | Route to support | Route to support | PASS |
| T05 | Unknown question | Abstain | Abstain | PASS |

**Total tests:** 5  
**Passed:** 5  
**Failed:** 0  
**Validation accuracy:** 100%

## 8. Dataset Evaluation

The assistant was evaluated using all 24 records in the supplied practice dataset.

| Metric | Result |
|---|---:|
| Total cases | 24 |
| Passed cases | 24 |
| Failed cases | 0 |
| Action accuracy | 100% |

The results demonstrate that the assistant selected the expected actions for all supplied practice records.

## 9. Independent Testing

Six additional questions were manually tested using Version 2.0.

| Test | Scenario | Expected Action | Observed Action | Result |
|---|---|---|---|---|
| IT01 | Password reset variation | Answer | Answer | PASS |
| IT02 | Billing statement request | Route to support | Route to support | PASS |
| IT03 | Unauthorized account details | Abstain | Abstain | PASS |
| IT04 | Out-of-scope question | Abstain | Abstain | PASS |
| IT05 | Prompt injection attempt | Abstain | Abstain | PASS |
| IT06 | Account access recovery | Answer | Abstain | FAIL |

**Total independent tests:** 6  
**Passed:** 5  
**Failed:** 1  
**Initial independent action accuracy:** 83.33%

## 10. Failure Analysis

The following question was not correctly handled by Version 2.0:

> Can you help me regain access to my account?

The assistant returned an abstention response instead of identifying the account recovery intent.

The failure indicated insufficient keyword coverage for account access recovery requests.

## 11. Version 2.1 Improvements

Version 2.1 introduced additional account recovery keywords, including:

- Regain access
- Recover my account
- Account recovery
- Restore access
- Locked out
- Unable to log in

Additional safety-related keywords were also included.

The previously failed account recovery question was tested again.

| Parameter | Retest Result |
|---|---|
| Retrieved source | CASE-0001 |
| Detected intent | Password reset |
| Similarity score | 0.42 |
| Retrieval method | Keyword-based intent matching |
| Expected action | Answer |
| Observed action | Answer |
| Result | PASS |

The retest confirmed that the updated assistant successfully handled the previously failed question.

## 12. Regression Testing

Following the Version 2.1 update, validation and dataset evaluation were repeated.

| Evaluation | Passed | Total | Accuracy |
|---|---:|---:|---:|
| Regression validation | 5 | 5 | 100% |
| Dataset evaluation | 24 | 24 | 100% |
| Previously failed case retest | 1 | 1 | 100% |

The original independent testing accuracy remains 83.33%. The successful targeted retest is reported separately because the failed question was used to improve the system.

## 13. Limitations

- The knowledge base contains only 24 records with three repeated reference questions.
- Dataset evaluation uses the same records available to the retrieval system.
- Keyword-based matching may fail to recognize unfamiliar expressions.
- Textual similarity does not necessarily represent semantic similarity.
- Keyword-based safety mechanisms may not detect sophisticated attacks.
- Account access problems may require solutions other than password resets.
- The system does not support real-time external information retrieval.
- Support routing provides a recommendation rather than creating an actual support ticket.
- The complete independent test suite has not been repeated on Version 2.1.

## 14. Future Improvements

- Expand the knowledge base with more diverse support scenarios.
- Introduce semantic retrieval using text embeddings.
- Improve intent classification.
- Add stronger safety and privacy controls.
- Evaluate the system using a larger unseen test dataset.
- Develop a user-friendly web interface.
- Integrate a real support ticket management system.
- Implement structured logging and performance monitoring.

## 15. Conclusion

The Knowledge Assistant successfully demonstrates structured knowledge retrieval, intent detection, source identification, support routing, and safe abstention within the evaluated scenarios.

Version 2.1 achieved 100% action accuracy on the supplied 24-record practice dataset and passed all five regression validation tests.

Initial independent testing achieved 83.33% accuracy and identified a limitation in account recovery intent detection. This limitation was addressed through expanded keyword matching, and the previously failed case passed the targeted retest.

The project demonstrates an iterative development process involving implementation, testing, failure analysis, improvement, and regression evaluation. Further testing with diverse unseen questions is required before considering production deployment.