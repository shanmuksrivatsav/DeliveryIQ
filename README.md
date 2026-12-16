# DeliveryIQ — AI-Powered Delivery Operations Intelligence Assistant

DeliveryIQ is an agentic AI-powered analytics platform designed for QuickDrop, a fictional food and grocery delivery company. It enables business users to explore operational data, investigate performance issues and retrieve business policies through natural language conversations.

The application combines SQL analytics, Python-based investigations, Retrieval-Augmented Generation (RAG), conversational memory and interactive visualizations within a unified web interface.

## 1. Project Objectives

- Enable natural language querying of operational datasets.
- Automate multi-step business performance investigations.
- Retrieve relevant policies with supporting document citations.
- Generate actionable, data-driven operational insights.
- Provide interactive dashboards and conversational visualizations.
- Maintain conversational context for follow-up questions.
- Ensure secure, read-only database access.

## 2. Key Features

- AI-powered conversational assistant
- Natural language to SQL conversion
- RAG-based business policy retrieval
- LangGraph agent orchestration
- Automated root-cause investigations
- Interactive operational dashboard
- Dynamic bar, line and pie charts
- 20-turn conversational memory
- SQL evidence and document citations
- Workspace, Dashboard and Assistant viewing modes
- Read-only SQL execution and query validation

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| LLM Provider | Groq |
| Language Model | GPT-OSS 20B |
| Agent Orchestration | LangGraph |
| LLM Integration | LangChain |
| Database | SQLite |
| Data Analysis | Pandas, NumPy |
| Vector Database | FAISS |
| Embedding Model | all-MiniLM-L6-v2 |
| Document Processing | PyPDF |
| Visualizations | Plotly |
| Testing | Pytest |

## 4. System Architecture

The application processes user questions through the following workflow:

1. User submits a natural language question.
2. Context Agent resolves conversational references.
3. Planner Agent identifies the intent and required tools.
4. Execution layer invokes SQL, RAG or Python analytics tools.
5. Response Agent combines the retrieved evidence.
6. Chart generation produces relevant visualizations.
7. Conversation memory stores the interaction.
8. Flask returns the response to the user interface.

The workflow supports multiple tool executions for complex operational investigations.

## 5. Dataset Overview

The project uses eight synthetic datasets representing QuickDrop operations from December 2025 to November 2026.

| Dataset | Records |
|---|---:|
| Orders | 50,000 |
| Deliveries | 42,612 |
| Cancellations | 7,388 |
| Customers | 10,000 |
| Merchants | 250 |
| Couriers | 500 |
| Customer Feedback | 27,874 |
| City Performance | 5 |

Cities covered: Bangalore, Hyderabad, Chennai, Mumbai and Delhi.

All datasets are synthetically generated and do not contain actual company or customer information.

## 6. Knowledge Base

The RAG system uses seven fictional business policy documents:

- Business Overview
- Delivery SLA Policy
- Cancellation Policy
- Courier Operations Guidelines
- Merchant Performance Guidelines
- Customer Experience Guidelines
- City Operations Guidelines

Documents are divided into text chunks, converted into 384-dimensional embeddings and indexed using FAISS for semantic retrieval.

## 7. Operational Dashboard

The dashboard provides eight key performance indicators and seven interactive visualizations covering:

- Monthly order trends
- City-wise cancellation rates
- City-wise delivery performance
- Cancellation reason distribution
- Delivery time categories
- Customer feedback distribution
- Peak versus non-peak performance

## 8. Key Business Findings

| Metric | Result |
|---|---:|
| Total Orders | 50,000 |
| Delivered Orders | 42,612 |
| Cancelled Orders | 7,388 |
| Completion Rate | 85.22% |
| Cancellation Rate | 14.78% |
| Average Delivery Time | 44.44 minutes |
| SLA Breach Rate | 65.62% |
| Average Customer Rating | 3.03/5 |

Bangalore recorded the highest cancellation rate at 19.17% and the highest average delivery time at 52.32 minutes.

Chennai demonstrated the strongest delivery performance, with an average delivery time of 34.33 minutes and a cancellation rate of 8.50%.

Merchant preparation time and travel time were identified as potential contributors to Bangalore's delivery delays.

These findings describe the generated synthetic dataset and should not be interpreted as real-world company performance.

## 9. Project Structure

```text
DeliveryIQ/
├── agents/
│   ├── context_agent.py
│   ├── planner.py
│   └── response_agent.py
├── data/
│   ├── raw/
│   └── database/
├── knowledge_base/
│   ├── documents/
│   └── faiss_index/
├── memory/
│   └── conversation.py
├── scripts/
│   ├── generate_data.py
│   ├── create_database.py
│   ├── generate_documents.py
│   └── build_vector_index.py
├── tools/
│   ├── sql_tool.py
│   ├── rag_tool.py
│   ├── analytics_tool.py
│   ├── chart_tool.py
│   └── dashboard_tool.py
├── static/
│   ├── css/
│   └── js/
├── templates/
│   └── index.html
├── tests/
│   └── test_system.py
├── docs/
├── app.py
├── config.py
├── workflow.py
├── requirements.txt
├── requirements-lock.txt
├── .env.example
├── .gitignore
└── README.md
```

## 10. Installation and Setup

### Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements-lock.txt
```

### Configure environment variables

```bash
cp .env.example .env
```

Update the `.env` file with a valid Groq API key and Flask secret key.

The default model configured for the project is:

```text
openai/gpt-oss-20b
```

The SSL certificate path may need to be adjusted depending on the operating system and network configuration.

### Generate project resources

The generated datasets, database and knowledge base are included in the project. To regenerate them, execute:

```bash
python scripts/generate_data.py
python scripts/create_database.py
python scripts/generate_documents.py
python scripts/build_vector_index.py
```

These commands rebuild the generated project resources. Use only trusted, locally generated FAISS index files.

### Start the application

```bash
python app.py
```

Open the following URL in a browser:

```text
http://127.0.0.1:5000
```

## 11. Example Questions

- How many orders were placed?
- Which city has the highest cancellation rate?
- How many orders were cancelled there?
- Compare cancellation rates across all cities.
- Show a pie chart of cancellation reasons.
- Show monthly order trends.
- What is the delivery SLA policy?
- Is Bangalore meeting the cancellation rate target?
- Why are deliveries delayed in Bangalore?
- Analyze courier performance in Delhi.
- Analyze customer experience in Mumbai.

## 12. Testing

Run the automated system tests:

```bash
python -m pytest tests/test_system.py -v
```

| Testing Category | Passed | Total |
|---|---:|---:|
| Automated System Tests | 35 | 35 |
| Manual Functional Tests | 12 | 12 |
| Frontend Regression Tests | 10 | 10 |
| Total | 57 | 57 |

Automated tests were rerun successfully after increasing conversational memory to 20 turns.

Testing covers database integrity, SQL security, dashboard calculations, memory management, chart generation, API endpoints and session isolation.

Manual testing covers natural language responses, policy retrieval, multi-step investigations and frontend functionality.

## 13. Security and Data Privacy

- Read-only SQLite database connections.
- SQL execution restricted to approved tables and functions.
- Destructive SQL operations blocked.
- Query execution time and result size limits.
- Environment-based API credential management.
- Session-specific conversational memory.
- Synthetic operational data and fictional business policies.

## 14. Current Limitations

- LLM availability depends on Groq API connectivity and rate limits.
- Conversation memory retains the latest 20 turns and resets when the server restarts.
- Longer conversations may increase token consumption.
- LLM-generated SQL and interpretations may require validation.
- The current FAISS integration produces a dependency deprecation warning.
- End-to-end API timeout handling requires further validation.
- The application is intended for local demonstration rather than production deployment.

## 15. Future Enhancements

- Persistent conversational memory
- Conversation summarization
- Multi-provider LLM support
- Improved API failure handling
- User authentication and role-based access
- Real-time operational data integration
- Automated anomaly detection
- Predictive delivery performance analytics

## 16. Conclusion

DeliveryIQ demonstrates how agentic AI, structured data analytics and document retrieval can be integrated into a unified business intelligence platform.

The system enables business users to investigate operational challenges, retrieve relevant policies and visualize performance metrics through natural language interactions.

Developed as part of the Nineleaps AI Training Capstone Project.