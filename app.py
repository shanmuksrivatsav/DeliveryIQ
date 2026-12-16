import os
import secrets

from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    session
)

from workflow import ask_deliveryiq
from memory.conversation import conversation_memory
from tools.dashboard_tool import get_dashboard_data


# --------------------------------------------------
# 1. Flask configuration
# --------------------------------------------------

app = Flask(__name__)

app.secret_key = (
    os.getenv("FLASK_SECRET_KEY")
    or secrets.token_hex(32)
)

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    MAX_CONTENT_LENGTH=32 * 1024
)


# --------------------------------------------------
# 2. Conversation session management
# --------------------------------------------------

def get_session_id():

    if "conversation_id" not in session:

        session["conversation_id"] = (
            conversation_memory.create_session()
        )

    return session["conversation_id"]


# --------------------------------------------------
# 3. Main dashboard page
# --------------------------------------------------

@app.route("/")
def index():

    get_session_id()

    return render_template("index.html")


# --------------------------------------------------
# 4. Dashboard API
# --------------------------------------------------

@app.route("/api/dashboard", methods=["GET"])
def dashboard():

    try:

        data = get_dashboard_data()

        return jsonify({
            "status": "success",
            "data": data
        })

    except Exception:

        app.logger.exception(
            "Dashboard loading failed"
        )

        return jsonify({
            "status": "error",
            "message": "Unable to load dashboard data."
        }), 500


# --------------------------------------------------
# 5. Chatbot API
# --------------------------------------------------

@app.route("/api/chat", methods=["POST"])
def chat():

    try:

        payload = request.get_json(silent=True)

        if not isinstance(payload, dict):

            return jsonify({
                "status": "error",
                "message": "Invalid request."
            }), 400

        question = payload.get("question", "")

        if not isinstance(question, str):

            return jsonify({
                "status": "error",
                "message": "Question must be text."
            }), 400

        question = question.strip()

        if not question:

            return jsonify({
                "status": "error",
                "message": "Please enter a question."
            }), 400

        if len(question) > 2000:

            return jsonify({
                "status": "error",
                "message": (
                    "Question must not exceed "
                    "2000 characters."
                )
            }), 400

        session_id = get_session_id()

        result = ask_deliveryiq(
            question,
            session_id=session_id
        )

        # Extract executed SQL queries

        sql_queries = []

        for item in result.get("evidence", []):

            if (
                item.get("tool") == "sql"
                and item.get("status") == "success"
            ):

                sql = item.get(
                    "result", {}
                ).get("sql")

                if sql:

                    sql_queries.append(sql)

        return jsonify({
            "status": (
                "error" if result.get("error")
                else "success"
            ),
            "question": result["question"],
            "resolved_question": result[
                "resolved_question"
            ],
            "answer": result["answer"],
            "intent": result["intent"],
            "tools_used": result["tools_used"],
            "sources": result["sources"],
            "charts": result["charts"],
            "sql_queries": sql_queries,
            "memory_turns": result["memory_turns"]
        })

    except Exception:

        app.logger.exception(
            "Chat request failed"
        )

        return jsonify({
            "status": "error",
            "message": (
                "Unable to process your question. "
                "Please try again."
            )
        }), 500


# --------------------------------------------------
# 6. Conversation history API
# --------------------------------------------------

@app.route("/api/history", methods=["GET"])
def history():

    session_id = get_session_id()

    history_data = conversation_memory.get_history(
        session_id
    )

    return jsonify({
        "status": "success",
        "history": history_data,
        "total_turns": len(history_data)
    })


# --------------------------------------------------
# 7. Reset conversation API
# --------------------------------------------------

@app.route("/api/reset", methods=["POST"])
def reset():

    session_id = get_session_id()

    conversation_memory.clear_session(
        session_id
    )

    return jsonify({
        "status": "success",
        "message": "Conversation memory cleared.",
        "memory_turns": 0
    })


# --------------------------------------------------
# 8. Application health check
# --------------------------------------------------

@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({
        "status": "success",
        "application": "DeliveryIQ",
        "message": "Application is running."
    })


# --------------------------------------------------
# 9. Start Flask application
# --------------------------------------------------

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )