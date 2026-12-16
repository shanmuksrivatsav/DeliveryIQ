# DeliveryIQ
## AI-Powered Delivery Operations Intelligence Assistant

**Organization:** Nineleaps  
**Project:** AI Training Capstone  
**Date:** December 2026  
**Business Domain:** Food and Grocery Delivery Operations

---

## 1. Executive Summary

DeliveryIQ is an agentic AI-powered business intelligence platform developed for QuickDrop, a fictional food and grocery delivery company.

The platform enables business users to interact with operational datasets through natural language questions, retrieve business policies, investigate performance issues and generate interactive visualizations.

The system integrates structured SQL analytics, Python-based operational investigations, Retrieval-Augmented Generation (RAG), LangGraph orchestration and conversational memory within a unified Flask web application.

The project uses 50,000 synthetic orders, eight operational datasets and seven business policy documents.

A total of 57 planned functional, automated and frontend regression tests passed during their respective testing stages.

## 2. Business Problem

Delivery platforms generate large volumes of operational data across orders, deliveries, cancellations, merchants, couriers and customer feedback.

Traditional reporting systems require users to manually explore dashboards, write SQL queries and refer to separate business policy documents.

This creates several challenges:

- Dependency on technical teams for analytical queries.
- Time-consuming operational investigations.
- Difficulty identifying potential contributors to delivery delays.
- Limited integration between operational metrics and business policies.
- Fragmented access to business information.
- Lack of conversational context during analytical investigations.

DeliveryIQ addresses these challenges through a unified conversational intelligence platform.

## 3. Project Objectives

- Enable natural language interaction with operational datasets.
- Generate accurate SQL-based business metrics.
- Retrieve relevant business policies using semantic search.
- Automate multi-step operational investigations.
- Compare actual performance against business targets.
- Generate interactive charts and supporting evidence.
- Maintain conversational context across follow-up questions.
- Ensure secure and restricted database access.

## 4. Proposed Solution

DeliveryIQ combines three primary analytical capabilities:

### Structured Data Analytics

Converts natural language questions into SQL queries and retrieves operational metrics from the SQLite database.

### Retrieval-Augmented Generation

Retrieves relevant information from fictional business policy documents using embeddings and FAISS similarity search.

### Python-Based Operational Investigations

Performs detailed analytical investigations involving multiple operational metrics, comparisons and potential contributing factors.

These capabilities are coordinated through a LangGraph workflow that selects the appropriate tools based on user intent.

## 5. Technology Stack

| Component | Technology |
|---|---|
| Programming | Python |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| LLM | GPT-OSS 20B |
| LLM Provider | Groq |
| Agent Framework | LangGraph |
| LLM Integration | LangChain |
| Database | SQLite |
| Data Processing | Pandas, NumPy |
| Vector Store | FAISS |
| Embedding Model | all-MiniLM-L6-v2 |
| Document Processing | PyPDF |
| Visualization | Plotly |
| Testing | Pytest |

## 6. Implementation Methodology

### Phase 1: Environment Setup

Configured the Python virtual environment, project dependencies, API credentials and application directory structure.

### Phase 2: Synthetic Data Generation

Generated eight operational datasets covering five cities and twelve months of delivery operations.

### Phase 3: Database Development

Created a relational SQLite database with primary keys, foreign keys, indexes and calculated delivery metrics.

### Phase 4: Knowledge Base Development

Created seven fictional business policy documents containing operational guidelines, business definitions and performance targets.

### Phase 5: RAG Implementation

Extracted document text, generated embeddings and created a FAISS vector index for semantic retrieval.

### Phase 6: SQL Analytics

Developed a natural language to SQL pipeline with read-only database access, query validation and execution restrictions.

### Phase 7: Python Analytics

Implemented detailed investigations for:

- Delivery delays
- Order cancellations
- Courier performance
- Merchant performance
- Customer experience

### Phase 8: Agentic AI Workflow

Developed context resolution, intent planning, tool execution and response synthesis using LangGraph.

### Phase 9: Conversational Memory

Implemented session-specific memory retaining the latest 20 conversation turns.

### Phase 10: Web Application

Developed a Flask-based application containing an operational dashboard, conversational assistant and interactive visualizations.

### Phase 11: Testing and Validation

Performed functional testing, automated system testing, SQL security validation and frontend regression testing.

### Phase 12: Documentation

Prepared technical documentation, data dictionary, architecture diagrams, testing report and demonstration guide.

## 7. Dataset Overview

The synthetic datasets represent operations from December 2025 to November 2026.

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

The five operational cities are Bangalore, Hyderabad, Chennai, Mumbai and Delhi.

The generated data contains intentionally simulated operational differences to support meaningful analytical investigations.

## 8. Knowledge Base

The RAG system contains seven fictional business policy documents:

1. Business Overview
2. Delivery SLA Policy
3. Cancellation Policy
4. Courier Operations Guidelines
5. Merchant Performance Guidelines
6. Customer Experience Guidelines
7. City Operations Guidelines

The documents are processed into 26 text chunks and converted into 384-dimensional embeddings.

The system retrieves the four most relevant chunks for policy-related tasks and uses them as supporting evidence during response generation.

## 9. Agentic AI Architecture

The application contains three primary intelligent agents.

### Context Agent

Resolves conversational references and converts follow-up questions into standalone analytical requests.

### Planner Agent

Identifies user intent and determines the appropriate tools required to answer the question.

### Response Agent

Combines SQL results, Python analysis and retrieved policy documents into a business-friendly response.

The tool execution layer supports multiple analytical tasks within a single request.

## 10. Operational Dashboard

The dashboard provides eight key performance indicators and seven interactive visualizations.

The visualizations cover:

- Monthly order trends
- City-wise cancellation rates
- City-wise delivery performance
- Cancellation reason distribution
- Delivery time categories
- Customer feedback distribution
- Peak versus non-peak performance

The application provides three viewing modes:

- Workspace: Dashboard and assistant side by side.
- Dashboard: Full-width operational analytics.
- Assistant: Full-width conversational interface.

The interface follows a monochrome design while retaining colored analytical visualizations.

## 11. Business Analysis and Findings

### 11.1 Overall Operational Performance

| Metric | Actual Performance |
|---|---:|
| Total Orders | 50,000 |
| Delivered Orders | 42,612 |
| Cancelled Orders | 7,388 |
| Completion Rate | 85.22% |
| Cancellation Rate | 14.78% |
| Average Delivery Time | 44.44 minutes |
| SLA Breach Rate | 65.62% |
| Average Customer Rating | 3.03/5 |

The simulated platform demonstrates significant opportunities for improvement in delivery efficiency, cancellation management and customer experience.

### 11.2 Business Policy Compliance

| Metric | Actual | Policy Target | Status |
|---|---:|---:|---|
| Average Delivery Time | 44.44 min | 40 min SLA reference | Above Reference |
| Cancellation Rate | 14.78% | At most 10% | Not Met |
| SLA Breach Rate | 65.62% | At most 15% | Not Met |
| Average Preparation Time | 16.19 min | At most 15 min | Not Met |
| Average Assignment Time | 3.44 min | At most 5 min | Met |
| Average Customer Rating | 3.03 | At least 4.00 | Not Met |

The 40-minute delivery SLA applies to individual deliveries. Average delivery time is compared against this reference for descriptive purposes, while SLA breach rate measures actual compliance.

### 11.3 City Performance

| City | Cancellation Rate | Average Delivery Time | SLA Breach Rate |
|---|---:|---:|---:|
| Bangalore | 19.17% | 52.32 min | 93.46% |
| Mumbai | 14.98% | 48.48 min | 84.72% |
| Delhi | 15.69% | 43.89 min | 66.67% |
| Hyderabad | 12.89% | 39.23 min | 44.80% |
| Chennai | 8.50% | 34.33 min | 23.03% |

Bangalore recorded the highest cancellation rate, average delivery time and SLA breach rate.

Chennai demonstrated the strongest overall performance among the five cities. However, its SLA breach rate remained above the defined policy target.

### 11.4 Cancellation Analysis

| Cancellation Reason | Count |
|---|---:|
| Merchant Unavailable | 2,291 |
| Courier Unavailable | 2,243 |
| Customer Cancellation | 1,543 |
| Payment Failure | 921 |
| Other | 390 |

Merchant and courier unavailability together account for approximately 61.37% of all cancellations.

This indicates that merchant coordination and courier availability are important areas for further operational investigation.

### 11.5 Peak-Hour Performance

| Metric | Non-Peak | Peak |
|---|---:|---:|
| Delivered Orders | 30,432 | 12,180 |
| Average Delivery Time | 42.45 min | 49.40 min |
| Average Assignment Time | 3.00 min | 4.55 min |
| SLA Breach Rate | 59.25% | 81.55% |

Peak-period deliveries took an average of 6.95 minutes longer than non-peak deliveries.

The SLA breach rate increased by 22.30 percentage points during peak periods.

These observations suggest that peak-period operations require closer monitoring.

## 12. Multi-Step Operational Investigation

### Investigation: Why Are Deliveries Delayed in Bangalore?

The system performs a multi-step investigation combining Python analytics and policy retrieval.

### Supporting Metrics

| Metric | Bangalore | Platform Average |
|---|---:|---:|
| Average Delivery Time | 52.32 min | 44.44 min |
| Average Preparation Time | 20.13 min | 16.19 min |
| Average Assignment Time | 3.02 min | 3.44 min |
| Average Pickup Time | 20.13 min | 16.20 min |
| Average Travel Time | 32.19 min | 28.24 min |
| SLA Breach Rate | 93.46% | 65.62% |

### Key Findings

- Bangalore's average delivery time is 7.88 minutes above the platform average.
- Merchant preparation takes 3.94 minutes longer than the platform average.
- Travel duration is 3.95 minutes above the platform average.
- Courier assignment is comparatively faster than the platform average.
- Bangalore's SLA breach rate exceeds the platform average by 27.84 percentage points.
- Merchant preparation and travel duration are important potential contributors to delivery delays.

### Additional Investigation

Bangalore's average delivery duration varies across operational conditions:

- Peak period: 57.57 minutes.
- Non-peak period: 50.33 minutes.
- High traffic: 55.21 minutes.
- Low traffic: 47.49 minutes.
- Rainy weather: 58.79 minutes.
- Clear weather: 51.23 minutes.

The results identify associations between operational conditions and delivery delays. They do not establish independent causal effects.

### Investigation Outcome

The assistant combines calculated operational metrics, relevant business policies and a comparison chart to provide an evidence-supported explanation.

Merchant preparation and courier assignment can occur concurrently. Consequently, preparation and assignment durations are not directly added together when calculating total delivery duration.

## 13. Customer Experience Analysis

The platform contains 27,874 submitted customer reviews.

| Feedback Category | Reviews |
|---|---:|
| Positive | 11,243 |
| Neutral | 5,983 |
| Negative | 10,648 |

An investigation of Mumbai customer experience identified the following relationship:

| Delivery Category | Average Rating | Negative Feedback Rate |
|---|---:|---:|
| On Time | 4.01 | 7.02% |
| Delayed | 2.46 | 54.72% |

Delayed deliveries are associated with lower customer ratings and a higher proportion of negative feedback.

These results apply to submitted reviews rather than all customers.

## 14. Business Recommendations

### Merchant Operations

- Monitor merchants with consistently high preparation durations.
- Review merchant availability before accepting orders.
- Investigate preparation delays during peak periods.
- Track merchant-level SLA performance.

### Courier Operations

- Review courier allocation during peak periods.
- Investigate courier-related cancellations.
- Monitor assignment and travel durations independently.
- Evaluate delivery routing and traffic-related delays.

### City Operations

- Prioritize detailed operational reviews in Bangalore.
- Investigate Mumbai's comparatively high travel durations.
- Examine peak-hour assignment delays in Delhi.
- Study Chennai's relatively stronger operational performance.

### Customer Experience

- Improve communication regarding expected delivery times.
- Monitor negative feedback associated with delayed orders.
- Investigate recurring customer complaints.
- Track customer ratings alongside SLA performance.

These recommendations represent potential operational actions. Their effectiveness would require validation using real operational data and controlled evaluation.

## 15. Security and Reliability

The application implements:

- Read-only SQLite database connections.
- SQL statement validation.
- Restricted database tables and functions.
- Query execution timeout controls.
- Maximum query result size of 500 rows.
- Environment-based API credentials.
- Session-specific conversation memory.
- User input validation.
- Synthetic operational data.

The application blocks tested destructive SQL operations and unauthorized database access.

## 16. Testing Results

| Testing Category | Passed | Total |
|---|---:|---:|
| Manual Functional Tests | 12 | 12 |
| Automated System Tests | 35 | 35 |
| Frontend Regression Tests | 10 | 10 |
| Total | 57 | 57 |

The latest automated test execution completed successfully in 3.06 seconds.

Testing validated database integrity, SQL restrictions, dashboard metrics, conversation memory, chart generation and Flask API functionality.

Manual testing validated natural language analytics, policy retrieval, multi-step investigations and frontend behavior.

## 17. Challenges and Resolutions

| Challenge | Resolution |
|---|---|
| SSL certificate verification errors | Configured system certificate bundle |
| Unavailable initial LLM model | Selected a supported GPT-OSS model |
| Slow response generation | Switched to GPT-OSS 20B |
| Valid SQL queries blocked | Refined SQL authorization rules |
| Unintended SQL date filters | Improved planner and SQL generation instructions |
| Limited conversational context | Increased memory from 5 to 20 turns |
| Groq API rate limits | Corrected active model configuration and restored service |
| Frontend usability | Redesigned into a monochrome split workspace |

## 18. Business Value

DeliveryIQ demonstrates the potential to:

- Reduce dependency on manual SQL query development.
- Simplify access to operational metrics.
- Accelerate business performance investigations.
- Integrate business policies with operational analytics.
- Improve accessibility of analytical insights.
- Support interactive and contextual decision-making.

These are intended benefits demonstrated through the prototype. Quantified business impact has not been measured in a production environment.

## 19. Current Limitations

- Operational datasets and business policies are synthetic.
- External LLM API availability and rate limits affect chatbot functionality.
- Conversation memory is temporary and limited to 20 turns.
- Longer conversations may increase token consumption.
- LLM-generated SQL and responses may require validation.
- Observed operational relationships do not establish causation.
- The current FAISS integration generates a deprecation warning.
- Production-scale performance and security testing have not been conducted.
- Persistent storage and production authentication are not implemented.

## 20. Future Enhancements

- Persistent conversational memory.
- Conversation summarization.
- Multi-provider LLM integration.
- Improved API error handling and recovery.
- Real-time operational data integration.
- Predictive delivery delay analytics.
- Automated anomaly detection.
- User authentication and role-based access.
- Automated operational alerts.
- Production deployment and monitoring.

## 21. Conclusion

DeliveryIQ successfully demonstrates the integration of agentic AI, structured data analytics, semantic document retrieval and interactive business intelligence.

The application enables users to retrieve operational metrics, investigate delivery performance, evaluate business policy compliance and explore insights through natural language conversations.

The project demonstrates how modern AI technologies can complement traditional business intelligence systems by making analytical capabilities more accessible and interactive.

DeliveryIQ provides a functional foundation for future development into a production-oriented operational intelligence platform.