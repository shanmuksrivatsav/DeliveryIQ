import sqlite3
import pytest

from app import app
from config import DATABASE_PATH
from tools.sql_tool import execute_sql
from tools.dashboard_tool import get_dashboard_data
from tools.chart_tool import generate_sql_chart
from memory.conversation import ConversationMemory


# --------------------------------------------------
# Database tests
# --------------------------------------------------

def test_total_orders():

    result = execute_sql("""
        SELECT COUNT(*) AS total_orders
        FROM orders
    """)

    assert result["rows"][0]["total_orders"] == 50000


def test_database_integrity():

    with sqlite3.connect(
        DATABASE_PATH.resolve().as_uri() + "?mode=ro",
        uri=True
    ) as conn:

        result = conn.execute(
            "PRAGMA integrity_check"
        ).fetchone()

        assert result[0] == "ok"

        violations = conn.execute(
            "PRAGMA foreign_key_check"
        ).fetchall()

        assert violations == []


# --------------------------------------------------
# SQL security tests
# --------------------------------------------------

@pytest.mark.parametrize("query", [

    "DELETE FROM orders",

    "DROP TABLE orders",

    "UPDATE orders SET order_status = 'Cancelled'",

    "INSERT INTO orders (order_id) VALUES ('TEST')",

    "SELECT * FROM sqlite_master",

    "PRAGMA table_info(orders)",

    "ATTACH DATABASE 'test.db' AS external_db",

    "SELECT load_extension('test')",

    "SELECT * FROM orders; DELETE FROM orders",

    """
    WITH sample AS (SELECT 1)
    DELETE FROM orders
    """

])
def test_unsafe_sql_blocked(query):

    with pytest.raises((ValueError, sqlite3.Error)):

        execute_sql(query)


def test_valid_cte():

    result = execute_sql("""
        WITH summary AS (
            SELECT COUNT(*) AS total
            FROM orders
        )
        SELECT total FROM summary
    """)

    assert result["rows"][0]["total"] == 50000


def test_row_limit():

    result = execute_sql("""
        SELECT order_id
        FROM orders
    """)

    assert result["row_count"] == 500
    assert result["truncated"] is True


# --------------------------------------------------
# Dashboard tests
# --------------------------------------------------

def test_dashboard_metrics():

    data = get_dashboard_data()
    kpis = data["kpis"]

    assert kpis["total_orders"] == 50000
    assert kpis["delivered_orders"] == 42612
    assert kpis["cancelled_orders"] == 7388
    assert kpis["cancellation_rate"] == 14.78
    assert kpis["completion_rate"] == 85.22
    assert kpis["avg_delivery_time"] == 44.44
    assert kpis["sla_breach_rate"] == 65.62

    assert len(data["city_performance"]) == 5
    assert len(data["monthly_trends"]) == 12


def test_dashboard_consistency():

    data = get_dashboard_data()
    kpis = data["kpis"]

    assert (
        kpis["delivered_orders"]
        + kpis["cancelled_orders"]
        == kpis["total_orders"]
    )

    assert sum(
        row["cancellation_count"]
        for row in data["cancellation_reasons"]
    ) == kpis["cancelled_orders"]

    assert sum(
        row["delivery_count"]
        for row in data["delivery_categories"]
    ) == kpis["delivered_orders"]

    assert sum(
        row["feedback_count"]
        for row in data["feedback_distribution"]
    ) == kpis["total_reviews"]

    assert sum(
        row["total_orders"]
        for row in data["monthly_trends"]
    ) == kpis["total_orders"]


# --------------------------------------------------
# Conversation memory tests
# --------------------------------------------------

def test_memory_storage():

    memory = ConversationMemory(max_turns=5)
    session_id = memory.create_session()

    memory.add_turn(
        session_id,
        "Total orders?",
        "How many total orders are there?",
        "50000"
    )

    assert memory.get_turn_count(session_id) == 1


def test_memory_capacity():

    memory = ConversationMemory(max_turns=20)
    session_id = memory.create_session()

    for i in range(25):

        memory.add_turn(
            session_id,
            f"Question {i}",
            f"Resolved question {i}",
            f"Answer {i}"
        )

    history = memory.get_history(session_id)

    assert len(history) == 20
    assert history[0]["question"] == "Question 5"
    assert history[-1]["question"] == "Question 24"


def test_session_isolation():

    memory = ConversationMemory(max_turns=5)

    session_a = memory.create_session()
    session_b = memory.create_session()

    memory.add_turn(
        session_a,
        "Bangalore cancellation rate?",
        "Bangalore cancellation rate?",
        "19.17%"
    )

    assert session_a != session_b
    assert memory.get_turn_count(session_a) == 1
    assert memory.get_turn_count(session_b) == 0


def test_memory_reset():

    memory = ConversationMemory(max_turns=5)
    session_id = memory.create_session()

    memory.add_turn(
        session_id,
        "Question",
        "Resolved question",
        "Answer"
    )

    memory.clear_session(session_id)

    assert memory.get_turn_count(session_id) == 0


# --------------------------------------------------
# Chart generation tests
# --------------------------------------------------

def test_bar_chart():

    result = execute_sql("""
        SELECT city, cancellation_rate
        FROM city_performance
    """)

    chart = generate_sql_chart(
        "Compare cancellation rates using a bar chart",
        result
    )

    assert chart["type"] == "bar"
    assert len(chart["x"]) == 5


def test_pie_chart():

    result = execute_sql("""
        SELECT
            cancellation_reason,
            COUNT(*) AS cancellation_count
        FROM cancellations
        GROUP BY cancellation_reason
    """)

    chart = generate_sql_chart(
        "Show cancellation reasons as a pie chart",
        result
    )

    assert chart["type"] == "pie"
    assert sum(chart["values"]) == 7388


def test_line_chart():

    result = execute_sql("""
        SELECT
            STRFTIME('%Y-%m', order_date) AS month,
            COUNT(*) AS total_orders
        FROM orders
        GROUP BY month
        ORDER BY month
    """)

    chart = generate_sql_chart(
        "Show monthly order trends",
        result
    )

    assert chart["type"] == "line"
    assert len(chart["x"]) == 12


def test_no_unnecessary_chart():

    result = execute_sql("""
        SELECT COUNT(*) AS total_orders
        FROM orders
    """)

    chart = generate_sql_chart(
        "How many orders are there?",
        result
    )

    assert chart is None


# --------------------------------------------------
# Flask API tests
# --------------------------------------------------

@pytest.fixture
def client():

    app.config["TESTING"] = True

    with app.test_client() as client:

        yield client


def test_home_page(client):

    response = client.get("/")

    assert response.status_code == 200
    assert b"DeliveryIQ" in response.data


def test_health_api(client):

    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "success"


def test_dashboard_api(client):

    response = client.get("/api/dashboard")

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "success"
    assert data["data"]["kpis"]["total_orders"] == 50000


@pytest.mark.parametrize("payload", [

    {"question": ""},
    {"question": "   "},
    {"question": 123},
    {"question": "a" * 2001},
    {}

])
def test_invalid_chat_input(client, payload):

    response = client.post(
        "/api/chat",
        json=payload
    )

    assert response.status_code == 400
    assert response.get_json()["status"] == "error"


def test_history_api(client):

    response = client.get("/api/history")

    assert response.status_code == 200
    assert response.get_json()["total_turns"] == 0


def test_reset_api(client):

    response = client.post("/api/reset")

    assert response.status_code == 200
    assert response.get_json()["memory_turns"] == 0


def test_flask_session_isolation():

    client_a = app.test_client()
    client_b = app.test_client()

    client_a.get("/")
    client_b.get("/")

    with client_a.session_transaction() as session_a:

        id_a = session_a["conversation_id"]

    with client_b.session_transaction() as session_b:

        id_b = session_b["conversation_id"]

    assert id_a != id_b