from typing import TypedDict
from tools.chart_tool import generate_charts_from_evidence
from langgraph.graph import StateGraph, START, END

from agents.planner import create_plan
from agents.response_agent import generate_final_response
from agents.context_agent import resolve_question

from memory.conversation import conversation_memory

from tools.rag_tool import retrieve_documents
from tools.sql_tool import generate_sql, execute_sql

from tools.analytics_tool import (
    investigate_delivery_delays,
    investigate_cancellations,
    analyze_couriers,
    analyze_merchants,
    analyze_customer_experience
)


# --------------------------------------------------
# 1. Agent state
# --------------------------------------------------

class AgentState(TypedDict, total=False):

    question: str
    original_question: str
    resolved_question: str
    session_id: str

    intent: str
    plan: dict
    evidence: list
    tools_used: list
    charts: list
    sources: list
    answer: str
    error: str


# --------------------------------------------------
# 2. Context resolution node
# --------------------------------------------------

def context_node(state):

    question = state["question"]
    session_id = state.get("session_id")

    if not session_id:

        return {
            "original_question": question,
            "resolved_question": question
        }

    try:

        resolved = resolve_question(
            question,
            session_id
        )

        return {
            "original_question": question,
            "resolved_question": resolved,
            "question": resolved
        }

    except Exception as error:

        print("Context resolution warning:", error)

        return {
            "original_question": question,
            "resolved_question": question
        }


# --------------------------------------------------
# 3. Planning node
# --------------------------------------------------

def planning_node(state):

    try:

        plan = create_plan(state["question"])

        return {
            "plan": plan,
            "intent": plan.get("intent", "")
        }

    except Exception as error:

        return {
            "error": str(error),
            "answer": (
                "Unable to understand the request. "
                "Please try rephrasing your question."
            )
        }


# --------------------------------------------------
# 4. Conditional routing
# --------------------------------------------------

def route_plan(state):

    if state.get("error"):
        return "finish"

    plan = state.get("plan", {})

    if not plan.get("tasks"):
        return "clarify"

    return "execute"


# --------------------------------------------------
# 5. Clarification node
# --------------------------------------------------

def clarification_node(state):

    message = state["plan"].get("clarification")

    return {
        "answer": message or (
            "Please provide more details about "
            "your business question."
        )
    }


# --------------------------------------------------
# 6. SQL execution
# --------------------------------------------------

def run_sql_task(question):

    previous_error = None

    for attempt in range(2):

        try:

            query = generate_sql(
                question,
                previous_error
            )

            return execute_sql(query)

        except Exception as error:

            previous_error = str(error)

    raise RuntimeError(previous_error)


# --------------------------------------------------
# 7. Analytics execution
# --------------------------------------------------

def run_analytics_task(city, analysis_type):

    functions = {
        "delivery_delay": investigate_delivery_delays,
        "cancellation": investigate_cancellations,
        "courier": analyze_couriers,
        "merchant": analyze_merchants,
        "customer_experience": analyze_customer_experience
    }

    if analysis_type not in functions:

        raise ValueError(
            "Unsupported analysis type."
        )

    if not isinstance(city, str):

        raise ValueError(
            "A valid city is required."
        )

    return functions[analysis_type](city)


# --------------------------------------------------
# 8. Tool execution node
# --------------------------------------------------

def execution_node(state):

    evidence = []
    tools_used = []
    charts = []
    sources = []

    for task in state["plan"]["tasks"]:

        tool_name = task["tool"]
        question = task["question"]

        try:

            if tool_name == "rag":

                result = retrieve_documents(
                    question,
                    k=4
                )

                for document in result:

                    source = (
                        f"{document['source']}, "
                        f"Page {document['page']}"
                    )

                    if source not in sources:

                        sources.append(source)

            elif tool_name == "sql":

                result = run_sql_task(question)

            elif tool_name == "analytics":

                result = run_analytics_task(
                    task.get("city"),
                    task.get("analysis_type")
                )

                if result.get("chart"):

                    charts.append(result["chart"])

            else:

                raise ValueError(
                    "Unsupported tool."
                )

            evidence.append({
                "tool": tool_name,
                "question": question,
                "status": "success",
                "result": result
            })

            if tool_name not in tools_used:

                tools_used.append(tool_name)

        except Exception as error:

            evidence.append({
                "tool": tool_name,
                "question": question,
                "status": "failed",
                "error": str(error)
            })

    charts = generate_charts_from_evidence(
        state["question"],
        evidence
    )

    return {
        "evidence": evidence,
        "tools_used": tools_used,
        "charts": charts,
        "sources": sources
    }


# --------------------------------------------------
# 9. Response generation node
# --------------------------------------------------

def response_node(state):

    if not state.get("tools_used"):

        return {
            "answer": (
                "Unable to retrieve the required "
                "information. Please try again."
            )
        }

    try:

        answer = generate_final_response(
            state["question"],
            state["evidence"]
        )

        return {
            "answer": answer
        }

    except Exception as error:

        return {
            "error": str(error),
            "answer": (
                "The analysis was executed, "
                "but response generation failed."
            )
        }


# --------------------------------------------------
# 10. Save conversation memory
# --------------------------------------------------

def memory_node(state):

    session_id = state.get("session_id")

    if session_id and state.get("answer"):

        conversation_memory.add_turn(
            session_id=session_id,
            question=state.get(
                "original_question",
                state["question"]
            ),
            resolved_question=state.get(
                "resolved_question",
                state["question"]
            ),
            answer=state["answer"]
        )

    return {}


# --------------------------------------------------
# 11. Build LangGraph workflow
# --------------------------------------------------

builder = StateGraph(AgentState)

builder.add_node(
    "context_agent",
    context_node
)

builder.add_node(
    "planner",
    planning_node
)

builder.add_node(
    "clarification",
    clarification_node
)

builder.add_node(
    "execute_tools",
    execution_node
)

builder.add_node(
    "response_agent",
    response_node
)

builder.add_node(
    "save_memory",
    memory_node
)


# Entry point

builder.add_edge(
    START,
    "context_agent"
)

builder.add_edge(
    "context_agent",
    "planner"
)


# Conditional planning routes

builder.add_conditional_edges(
    "planner",
    route_plan,
    {
        "execute": "execute_tools",
        "clarify": "clarification",
        "finish": "save_memory"
    }
)


# Successful execution path

builder.add_edge(
    "execute_tools",
    "response_agent"
)

builder.add_edge(
    "response_agent",
    "save_memory"
)


# Clarification path

builder.add_edge(
    "clarification",
    "save_memory"
)


# End workflow

builder.add_edge(
    "save_memory",
    END
)


deliveryiq_agent = builder.compile()


# --------------------------------------------------
# 12. Main application function
# --------------------------------------------------

def ask_deliveryiq(question, session_id=None):

    if session_id is None:

        session_id = conversation_memory.create_session()

    result = deliveryiq_agent.invoke({
        "question": question,
        "original_question": question,
        "session_id": session_id,
        "evidence": [],
        "tools_used": [],
        "charts": [],
        "sources": []
    })

    return {
        "session_id": session_id,
        "question": question,
        "resolved_question": result.get(
            "resolved_question",
            question
        ),
        "answer": result.get("answer", ""),
        "intent": result.get("intent", ""),
        "plan": result.get("plan", {}),
        "tools_used": result.get("tools_used", []),
        "evidence": result.get("evidence", []),
        "charts": result.get("charts", []),
        "sources": result.get("sources", []),
        "error": result.get("error"),
        "memory_turns": conversation_memory.get_turn_count(
            session_id
        )
    }