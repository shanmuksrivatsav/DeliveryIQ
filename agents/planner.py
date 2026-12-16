
import json
import re

from tools.rag_tool import get_llm


def create_plan(question):

    system_prompt = """
You are the planning agent for DeliveryIQ,
an operational intelligence assistant for
QuickDrop, a fictional delivery platform.

Select the appropriate tools to answer
the user's business question.

Available tools:

1. rag
   Business policies, operational targets,
   definitions, SLA and guidelines.

2. sql
   Actual database metrics, counts, averages,
   rankings, comparisons and trends.

3. analytics
   Detailed operational investigations
   for a specific city.

Supported analytics types:

- delivery_delay
- cancellation
- courier
- merchant
- customer_experience

Supported cities:

Bangalore, Hyderabad, Chennai, Mumbai, Delhi.

Bengaluru means Bangalore.

Rules:

1. Use rag for policy questions.
2. Use sql for factual numerical questions.
3. Use analytics for detailed investigations.
4. Use analytics and rag together for
   operational investigations involving targets.
5. Use sql and rag together when comparing
   actual performance against policy targets.
6. Multiple tools may be selected.
7. Analytics requires a valid city.
8. Never invent a city.
9. If a city is required but missing,
   request clarification.
10. For platform-wide comparisons, use sql.
11. Preserve requested filters and time periods.
12. Analytics supports full-period city
    investigations only. For specific date
    ranges, use sql instead.
13. Do not answer unrelated questions.
14. For policy retrieval, ask for the relevant
    policy definitions and numerical targets.
15. Return only valid JSON.
16. Questions asking why an operational problem
    is occurring require actual data analysis.
    Never use only RAG for such questions.

17. If a delivery delay investigation does not
    specify a city, ask the user which city
    they want to investigate.

18. For city-specific operational investigations,
    use both analytics and rag.

19. Distinguish general policy questions from
    actual operational performance questions.

20. For questions comparing actual performance
    against business targets, always retrieve
    both operational data and relevant policies.

21. Never replace a data investigation with
    a theoretical policy explanation.

22. If the user does not specify a date range,
    use the complete available dataset.

23. Never introduce latest-month, current-month,
    recent-period or other date filters unless
    explicitly requested by the user.

24. For full-period city-level cancellation rates,
    delivery times and SLA breach rates, prefer
    the city_performance table.

25. For visualization requests, retrieve the
    actual requested metrics and preserve
    the requested chart type.

Required JSON format:

{
    "intent": "brief description",
    "tasks": [
        {
            "tool": "rag or sql or analytics",
            "question": "specific tool question",
            "city": null,
            "analysis_type": null
        }
    ],
    "clarification": null
}

For clarification or unsupported questions,
return an empty tasks list and an appropriate
message in clarification.

For analytics tasks, populate city and
analysis_type with supported values.
"""

    response = get_llm().invoke([
        ("system", system_prompt),
        ("human", question)
    ])

    content = response.content.strip()

    content = re.sub(
        r"^```(?:json)?\s*",
        "",
        content,
        flags=re.IGNORECASE
    )

    content = re.sub(
        r"\s*```$",
        "",
        content
    )

    plan = json.loads(content)

    if not isinstance(plan.get("tasks"), list):

        raise ValueError(
            "Invalid planning response."
        )

    allowed_tools = {
        "rag", "sql", "analytics"
    }

    if len(plan["tasks"]) > 4:

        raise ValueError(
            "Too many tasks in execution plan."
        )

    for task in plan["tasks"]:

        if task.get("tool") not in allowed_tools:

            raise ValueError(
                "Unsupported tool selected."
            )

        if not task.get("question"):

            raise ValueError(
                "Tool question is missing."
            )

    return plan
