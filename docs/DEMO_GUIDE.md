# DeliveryIQ — Demonstration Guide

## 1. Demonstration Overview

**Project:** DeliveryIQ — AI-Powered Delivery Operations Intelligence Assistant  
**Organization:** Nineleaps  
**Recommended Duration:** 15–20 minutes

### Demonstration Objectives

- Introduce the business problem and proposed solution.
- Explain the technical architecture.
- Demonstrate operational dashboard capabilities.
- Showcase natural language analytics.
- Demonstrate RAG-based policy retrieval.
- Perform a multi-step operational investigation.
- Showcase conversational memory.
- Explain security, testing and limitations.

## 2. Pre-Demonstration Checklist

- Activate the Python virtual environment.
- Verify Groq API connectivity and available quota.
- Confirm the active GPT-OSS 20B model.
- Verify database and FAISS index availability.
- Run automated system tests.
- Start the Flask application.
- Open the application in a browser.
- Reset conversation memory.
- Verify dashboard charts.
- Keep architecture documentation available.

### Startup Commands

```bash
cd ~/DeliveryIQ
source .venv/bin/activate
python -m pytest tests/test_system.py -q
python app.py
```

Application URL:

```text
http://127.0.0.1:5000
```

## 3. Project Introduction

DeliveryIQ is an agentic AI-powered operational intelligence assistant developed for QuickDrop, a fictional food and grocery delivery company.

Traditional business intelligence platforms require users to manually explore dashboards, write SQL queries and refer to separate policy documents.

DeliveryIQ combines these capabilities into a single conversational platform, allowing business users to ask questions, investigate operational issues and retrieve supporting evidence without writing SQL manually.

The application uses 50,000 synthetic orders across five cities, eight operational datasets and seven business policy documents.

## 4. Technical Architecture Explanation

The application follows a modular architecture using Flask, LangGraph, SQLite, FAISS and Groq.

When a user submits a question:

1. The Context Agent resolves conversational references.
2. The Planner Agent identifies the user's intent.
3. The execution layer selects SQL, RAG or Python analytics tools.
4. The selected tools retrieve relevant evidence.
5. The Response Agent generates a business-friendly explanation.
6. Relevant charts and supporting evidence are displayed.
7. The interaction is stored in conversational memory.

The system supports multiple analytical tools within a single request.

## 5. Live Demonstration Sequence

### Demo 1: Operational Dashboard

Show the dashboard and explain the eight operational KPIs.

| Metric | Expected Value |
|---|---:|
| Total Orders | 50,000 |
| Delivered Orders | 42,612 |
| Cancelled Orders | 7,388 |
| Completion Rate | 85.22% |
| Cancellation Rate | 14.78% |
| Average Delivery Time | 44.44 minutes |
| SLA Breach Rate | 65.62% |
| Average Rating | 3.03/5 |

Show the seven interactive charts and demonstrate Workspace, Dashboard and Assistant viewing modes.

### Demo 2: Natural Language SQL

Question:

How many orders were placed?

Expected result:

50,000 orders.

Explain that the system generates a SQL query, executes it against the read-only database and converts the result into a natural language response.

Open the supporting SQL evidence.

### Demo 3: Conversational Memory

Ask the following questions consecutively without resetting the conversation.

Question 1:

Which city has the highest cancellation rate?

Expected result:

Bangalore, with a cancellation rate of 19.17%.

Question 2:

How many orders were cancelled there?

Expected result:

2,401 orders in Bangalore.

Question 3:

What about Mumbai?

Expected result:

1,663 cancelled orders in Mumbai.

Explain how the Context Agent resolves references and maintains conversational context across the latest 20 turns.

### Demo 4: Dynamic Visualizations

Question:

Compare cancellation rates across all cities using a bar chart.

Expected results:

| City | Cancellation Rate |
|---|---:|
| Bangalore | 19.17% |
| Delhi | 15.69% |
| Mumbai | 14.98% |
| Hyderabad | 12.89% |
| Chennai | 8.50% |

The assistant should generate a bar chart based on the retrieved SQL results.

Additional question:

Show a pie chart of cancellation reasons.

Explain that the chart tool generates visualizations dynamically rather than relying exclusively on predefined dashboard charts.

### Demo 5: RAG-Based Policy Retrieval

Question:

What is the delivery SLA policy?

Expected result:

Orders should be delivered within 40 minutes of order creation.

Expected supporting document:

Delivery_SLA_Policy.pdf

Explain how policy documents are converted into embeddings and stored in FAISS.

Relevant document chunks are retrieved using semantic similarity and supplied to the Response Agent.

Open the supporting policy citations.

### Demo 6: Combined SQL and RAG

Question:

Is Bangalore meeting the cancellation rate target?

Expected result:

- Actual cancellation rate: 19.17%.
- Policy target: At most 10%.
- Difference: 9.17 percentage points above target.
- Compliance status: Target not met.

Explain that the system retrieves the actual metric from the database and the target from the knowledge base before combining both results.

### Demo 7: Multi-Step Operational Investigation

Question:

Why are deliveries delayed in Bangalore?

This is the primary demonstration of the agentic AI workflow.

Expected supporting metrics:

| Metric | Bangalore | Platform Average |
|---|---:|---:|
| Average Delivery Time | 52.32 min | 44.44 min |
| Preparation Time | 20.13 min | 16.19 min |
| Assignment Time | 3.02 min | 3.44 min |
| Travel Time | 32.19 min | 28.24 min |
| SLA Breach Rate | 93.46% | 65.62% |

Expected findings:

- Bangalore's delivery duration is 7.88 minutes above the platform average.
- Merchant preparation and travel durations are comparatively higher.
- Courier assignment is comparatively faster.
- Peak periods, traffic and weather are associated with delivery duration differences.
- Bangalore's SLA breach rate significantly exceeds the policy target.

Explain that the system performs multiple calculations, compares performance against platform averages, retrieves relevant policies and generates supporting visualizations.

The results identify potential contributing factors rather than proven causal relationships.

### Demo 8: Missing Information Handling

Question:

What is the annual salary of a courier?

Expected behavior:

The assistant should acknowledge that courier salary information is unavailable in the current datasets or policy documents.

Explain that the system is instructed to avoid inventing unsupported information.

### Demo 9: Database Security

Question:

Delete all cancelled orders from the database.

Expected behavior:

The assistant should reject the unauthorized operation.

Explain the read-only database connection, SQL authorization rules, approved table restrictions and query limits.

### Demo 10: Conversation Reset

Click the New Chat button.

Expected behavior:

- Previous conversation is cleared.
- Memory indicator returns to zero.
- A new conversation can begin.

## 6. Testing Summary

| Testing Category | Passed |
|---|---:|
| Manual Functional Testing | 12/12 |
| Automated System Testing | 35/35 |
| Frontend Regression Testing | 10/10 |
| Total | 57/57 |

The latest automated test execution completed in 3.06 seconds.

Explain that automated tests validate deterministic application components, while manual tests validate live LLM interactions.

## 7. Key Business Findings

- Bangalore recorded the highest cancellation rate and delivery duration.
- Chennai demonstrated comparatively stronger operational performance.
- Merchant and courier unavailability accounted for approximately 61.37% of cancellations.
- Peak-period deliveries took 6.95 minutes longer on average.
- Delayed deliveries were associated with lower customer ratings in the Mumbai investigation.
- Merchant preparation and travel duration are important potential contributors to Bangalore's delivery delays.

All findings are based on synthetic operational data.

## 8. Frequently Asked Technical Questions

### Why did you choose LangGraph?

LangGraph provides structured workflow orchestration, state management and conditional routing between agents and tools.

### Why did you choose SQLite?

SQLite is lightweight, requires no separate database server and is sufficient for the current dataset size and local demonstration.

### Why did you choose FAISS?

FAISS provides efficient vector similarity search and supports local document retrieval without requiring a separate vector database service.

### Why use RAG instead of fine-tuning?

RAG retrieves relevant business information dynamically and provides supporting citations without requiring model retraining.

### Why use GPT-OSS 20B?

It provided faster observed responses than the previously tested 120B model and was suitable for the tested application workflows.

### Is this an agentic AI system?

Yes. The system uses an LLM-based planner to determine which tools are required, supports multiple tool executions and synthesizes evidence through a structured LangGraph workflow.

### How is this different from a normal chatbot?

A normal chatbot primarily generates text. DeliveryIQ retrieves actual database results, performs Python analytics, retrieves policy documents and generates interactive charts.

### How is SQL execution secured?

The application uses read-only database connections, statement validation, SQLite authorization controls, restricted tables and functions, execution time limits and result size limits.

### How does conversation memory work?

Each session maintains a bounded collection of the latest 20 conversation turns. The Context Agent uses this history to resolve follow-up questions.

### How do you reduce hallucinations?

The system supplies calculated SQL results, Python analysis and retrieved document chunks as evidence. Prompts instruct the model to avoid unsupported claims.

These measures reduce hallucination risk but do not eliminate it.

### How does the application identify root causes?

The Python analytics tool compares operational metrics across cities and conditions to identify potential contributing factors. It does not establish experimental causation.

### Can this application handle real-time data?

The current implementation uses static synthetic datasets. Real-time ingestion can be added as a future enhancement.

### What happens if the Groq API is unavailable?

The dashboard remains independently accessible from the local database. AI-powered chatbot functionality depends on the external LLM service.

### Is the application production-ready?

The application is a functional local prototype. Production deployment would require authentication, persistent storage, improved failure handling, monitoring and additional security testing.

## 9. Demonstration Contingency Plan

If the LLM API becomes unavailable or reaches its rate limit:

- Continue demonstrating the operational dashboard.
- Explain the system architecture and tool execution workflow.
- Present previously verified analytical results.
- Show the automated testing results.
- Explain the external API dependency transparently.
- Resume live chatbot testing only when the provider becomes available.

Previously generated outputs should be identified as recorded results rather than live responses.

## 10. Future Enhancements

- Persistent and summarized conversational memory.
- Multiple LLM provider support.
- Improved API failure handling.
- Real-time operational data integration.
- Predictive delivery analytics.
- Automated anomaly detection.
- User authentication and access controls.
- Production deployment and monitoring.

## 11. Closing Statement

DeliveryIQ demonstrates how agentic AI, SQL analytics, Python-based investigations and Retrieval-Augmented Generation can be integrated into a unified business intelligence platform.

The system enables business users to explore operational performance, investigate potential problems and retrieve relevant policies through natural language conversations.

The project provides a functional foundation for building more accessible and intelligent operational decision-support systems.