from collections import deque
from threading import RLock
from uuid import uuid4


class ConversationMemory:

    def __init__(self, max_turns=20):

        self.max_turns = max_turns
        self.sessions = {}
        self.lock = RLock()

    # Create a new conversation session

    def create_session(self):

        session_id = str(uuid4())

        with self.lock:
            self.sessions[session_id] = deque(
                maxlen=self.max_turns
            )

        return session_id

    # Store a conversation turn

    def add_turn(
        self,
        session_id,
        question,
        resolved_question,
        answer
    ):

        with self.lock:

            if session_id not in self.sessions:

                self.sessions[session_id] = deque(
                    maxlen=self.max_turns
                )

            self.sessions[session_id].append({
                "question": question,
                "resolved_question": resolved_question,
                "answer": answer
            })

    # Retrieve previous conversation turns

    def get_history(self, session_id):

        with self.lock:

            history = self.sessions.get(session_id, [])

            return [turn.copy() for turn in history]

    # Format history for the LLM

    def format_history(self, session_id):

        history = self.get_history(session_id)

        if not history:
            return "No previous conversation."

        formatted = []

        for index, turn in enumerate(history, start=1):

            formatted.append(
                f"Turn {index}\n"
                f"User: {turn['question']}\n"
                f"Resolved Question: "
                f"{turn['resolved_question']}\n"
                f"Assistant: {turn['answer'][:3000]}"
            )

        return "\n\n".join(formatted)

    # Clear a particular conversation

    def clear_session(self, session_id):

        with self.lock:

            if session_id in self.sessions:
                self.sessions[session_id].clear()

    # Delete a conversation session

    def delete_session(self, session_id):

        with self.lock:

            self.sessions.pop(session_id, None)

    # Count stored conversation turns

    def get_turn_count(self, session_id):

        return len(self.get_history(session_id))


# Shared memory instance

conversation_memory = ConversationMemory(
    max_turns=20
)