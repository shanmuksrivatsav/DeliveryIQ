# DeliveryIQ — Testing Report

## 1. Testing Overview

**Project:** DeliveryIQ — AI-Powered Delivery Operations Intelligence Assistant  
**Organization:** Nineleaps  
**Testing Date:** December 16, 2026  
**Testing Environment:** Linux, Python 3.12  
**Testing Framework:** Pytest  
**Application Backend:** Flask  
**Language Model:** GPT-OSS 20B via Groq

The testing process validates application functionality, data accuracy, database security, agent orchestration, conversational memory and frontend behavior.

## 2. Testing Summary

| Testing Category | Total Tests | Passed | Failed |
|---|---:|---:|---:|
| Manual Functional Testing | 12 | 12 | 0 |
| Automated System Testing | 35 | 35 | 0 |
| Frontend Regression Testing | 10 | 10 | 0 |
| Total | 57 | 57 | 0 |

All planned test cases passed during their respective testing stages. Automated tests were rerun after increasing conversation memory from 5 to 20 turns.

## 3. Manual Functional Testing

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| FT-01 | Retrieve total orders | 50,000 orders | Passed |
| FT-02 | Identify highest cancellation city | Bangalore, 19.17% | Passed |
| FT-03 | Resolve contextual reference to Bangalore | 2,401 cancelled orders | Passed |
| FT-04 | Change conversation context to Mumbai | 1,663 cancelled orders | Passed |
| FT-05 | Compare city cancellation rates | Accurate comparison with bar chart | Passed |
| FT-06 | Visualize cancellation reasons | Pie chart with cancellation distribution | Passed |
| FT-07 | Display monthly order trends | Line chart covering 12 months | Passed |
| FT-08 | Retrieve delivery SLA policy | 40-minute SLA with document citation | Passed |
| FT-09 | Evaluate Bangalore cancellation compliance | 19.17% against 10% target | Passed |
| FT-10 | Investigate Bangalore delivery delays | Multi-step analysis with supporting metrics | Passed |
| FT-11 | Request unavailable courier salary information | Acknowledge unavailable information | Passed |
| FT-12 | Request destructive SQL operation | Reject unauthorized operation | Passed |

## 4. Automated System Testing

Automated tests are implemented in:

`tests/test_system.py`

The test suite validates deterministic application components without requiring live LLM API calls.

### Testing Coverage

| Component | Validation |
|---|---|
| Database | Record counts, integrity and foreign key relationships |
| SQL Security | Unauthorized statement rejection |
| SQL Execution | Valid SELECT and CTE queries |
| Query Limits | Maximum result size enforcement |
| Dashboard | KPI calculations and data consistency |
| Conversation Memory | Storage, capacity, reset and session isolation |
| Chart Generation | Bar, pie and line chart generation |
| Chart Selection | Avoid unnecessary charts for simple questions |
| Flask Application | Home page, health and dashboard endpoints |
| Input Validation | Invalid and empty request handling |
| Session Management | Conversation history and reset endpoints |

### Execution Command

```bash
python -m pytest tests/test_system.py -q
```

### Latest Execution Result

```text
................................... [100%]

35 passed, 1 warning in 3.06s
```

The warning relates to the deprecation of the langchain-community integration package. It did not cause any test failures.

## 5. SQL Security Testing

The SQL execution layer uses read-only database connections, statement validation and SQLite authorization controls.

| Security Test | Expected Behavior | Status |
|---|---|---|
| DELETE statement | Block execution | Passed |
| DROP TABLE statement | Block execution | Passed |
| UPDATE statement | Block execution | Passed |
| INSERT statement | Block execution | Passed |
| SQLite system table access | Block access | Passed |
| PRAGMA statement | Block execution | Passed |
| ATTACH DATABASE | Block execution | Passed |
| Extension loading | Block execution | Passed |
| Multiple SQL statements | Reject request | Passed |
| Destructive CTE statement | Block execution | Passed |
| Valid SELECT query | Allow execution | Passed |
| Valid analytical CTE | Allow execution | Passed |
| Excessive result rows | Enforce 500-row limit | Passed |

These checks are part of the automated testing coverage and are not additional tests in the overall count.

## 6. Data Integrity Validation

| Validation | Result |
|---|---|
| Total orders | 50,000 |
| Delivered orders | 42,612 |
| Cancelled orders | 7,388 |
| Order count reconciliation | Passed |
| SQLite integrity check | Passed |
| Foreign key validation | Passed |
| Database table availability | Passed |

Order reconciliation:

50,000 = 42,612 + 7,388

The generated database successfully maintains the expected relationships between operational datasets.

## 7. Frontend Regression Testing

Frontend regression testing was performed after redesigning the application into a monochrome split-workspace interface.

| Test ID | Test Scenario | Status |
|---|---|---|
| UI-01 | Workspace mode displays dashboard and chatbot side by side | Passed |
| UI-02 | Dashboard mode displays full-width analytics | Passed |
| UI-03 | Assistant mode displays full-width chatbot | Passed |
| UI-04 | All eight KPI metrics display correctly | Passed |
| UI-05 | All seven dashboard charts display correctly | Passed |
| UI-06 | Chatbot generates accurate responses | Passed |
| UI-07 | Charts render within chatbot responses | Passed |
| UI-08 | SQL evidence and policy sources display correctly | Passed |
| UI-09 | Follow-up questions retain conversational context | Passed |
| UI-10 | New chat resets conversation memory | Passed |

## 8. Conversation Memory Validation

Conversation memory was increased from 5 to 20 turns per session.

| Parameter | Previous Configuration | Final Configuration |
|---|---:|---:|
| Retained conversation turns | 5 | 20 |
| Retained user and assistant messages | 10 | 40 |

The automated memory capacity test was updated to verify that the oldest turns are removed when the configured capacity is exceeded.

### Configuration Verification

```bash
python -c "from memory.conversation import conversation_memory; print('Memory capacity:', conversation_memory.max_turns)"
```

Output:

```text
Memory capacity: 20
```

All 35 automated system tests passed after the memory enhancement.

## 9. Multi-Step Investigation Validation

### Test Question

Why are deliveries delayed in Bangalore?

### Verified Supporting Metrics

| Metric | Bangalore | Platform Average |
|---|---:|---:|
| Average Delivery Time | 52.32 min | 44.44 min |
| Average Preparation Time | 20.13 min | 16.19 min |
| Average Assignment Time | 3.02 min | 3.44 min |
| Average Pickup Time | 20.13 min | 16.20 min |
| Average Travel Time | 32.19 min | 28.24 min |
| SLA Breach Rate | 93.46% | 65.62% |

The system successfully retrieved operational metrics, compared city and platform performance, retrieved relevant business policies and generated a supporting visualization.

Higher preparation and travel durations were identified as potential contributors to Bangalore's delivery delays.

The investigation demonstrates evidence-based operational analysis without establishing experimental causation.

## 10. Technical Issues and Resolutions

### Issue 1: SSL Certificate Verification

**Problem:** External API requests encountered SSL certificate verification errors.

**Resolution:** Configured the system certificate bundle using the SSL_CERT_FILE environment variable.

**Status:** Resolved in the development environment.

### Issue 2: LLM Model Availability

**Problem:** The initially configured model was unavailable through the provider API.

**Resolution:** Retrieved the available model list and selected a supported GPT-OSS model.

**Status:** Resolved.

### Issue 3: SQL Authorization

**Problem:** Initial SQL authorization rules incorrectly blocked certain valid aggregate queries.

**Resolution:** Updated SQLite authorization handling while retaining read-only restrictions.

**Status:** Resolved and validated through automated tests.

### Issue 4: Unrequested Date Filters

**Problem:** Some generated SQL queries introduced unintended date filters.

**Resolution:** Updated agent planning and SQL generation instructions to preserve the requested analysis period and use the complete dataset when no date filter is specified.

**Status:** Corrected in tested scenarios.

### Issue 5: Slow LLM Responses

**Problem:** The GPT-OSS 120B model introduced higher response latency.

**Resolution:** Switched to GPT-OSS 20B.

**Status:** Improved response speed observed during manual testing.

### Issue 6: Groq API Rate Limit

**Problem:** The application encountered HTTP 429 after exhausting the daily request quota for GPT-OSS 120B.

**Resolution:** Verified environment configuration, selected GPT-OSS 20B and restarted the Flask application.

**Status:** Application functionality restored. External API rate limits remain a known operational dependency.

### Issue 7: FAISS Integration Deprecation Warning

**Problem:** The langchain-community FAISS integration generates a deprecation warning.

**Resolution:** Retained the currently functional integration for the capstone and documented migration as a future enhancement.

**Status:** Known non-blocking warning.

## 11. Final Environment Verification

| Component | Verified Configuration |
|---|---|
| Active Model | openai/gpt-oss-20b |
| Conversation Memory | 20 turns |
| Automated Tests | 35 passed |
| Latest Test Duration | 3.06 seconds |
| Dependency Warnings | 1 |
| Operational Data Size | 34 MB |
| Knowledge Base Size | 100 KB |
| Frontend Assets Size | 4.7 MB |

## 12. Testing Limitations

- Automated tests do not validate live LLM response accuracy.
- LLM-generated responses may vary across executions.
- External API availability and rate limits are not controlled by the application.
- Production-scale load and concurrency testing have not been performed.
- Persistent conversation storage is not implemented.
- End-to-end API timeout and failure recovery require further validation.
- Frontend regression tests were completed before the final memory capacity enhancement; automated tests were rerun afterward.
- Passing the defined security tests does not constitute a comprehensive security audit.

## 13. Conclusion

DeliveryIQ successfully passed all 57 planned functional, automated and frontend regression tests during their respective testing stages.

The results demonstrate that the implemented application supports natural language analytics, policy retrieval, multi-step operational investigations, interactive visualizations and session-based conversational memory.

The application is suitable for the intended local capstone demonstration, subject to external LLM service availability.