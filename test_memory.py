from pprint import pprint

from workflow import ask_deliveryiq
from memory.conversation import conversation_memory


session_id = conversation_memory.create_session()

print("=" * 60)
print("DELIVERYIQ - CONVERSATIONAL ASSISTANT")
print("=" * 60)

print("\nCommands:")
print("exit    - Close assistant")
print("reset   - Clear conversation")
print("history - Display conversation history")

print("\nSession ID:", session_id)


while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":

        print("Exiting DeliveryIQ.")
        break

    if question.lower() == "reset":

        conversation_memory.clear_session(
            session_id
        )

        print("Conversation memory cleared.")
        continue

    if question.lower() == "history":

        print(
            conversation_memory.format_history(
                session_id
            )
        )

        continue

    if not question:
        continue

    try:

        result = ask_deliveryiq(
            question,
            session_id=session_id
        )

        print("\n--- ORIGINAL QUESTION ---")
        print(result["question"])

        print("\n--- RESOLVED QUESTION ---")
        print(result["resolved_question"])

        print("\n--- AGENT INTENT ---")
        print(result["intent"])

        print("\n--- TOOLS USED ---")
        print(result["tools_used"])

        print("\n--- DELIVERYIQ RESPONSE ---\n")
        print(result["answer"])

        if result["sources"]:

            print("\n--- RETRIEVED SOURCES ---")

            for source in result["sources"]:
                print("-", source)

        if result["charts"]:

            print("\n--- CHART DATA ---")
            pprint(result["charts"])

        print("\n--- MEMORY STATUS ---")
        print(
            "Stored turns:",
            result["memory_turns"]
        )

        if result["error"]:

            print("\nError:", result["error"])

        for item in result["evidence"]:

            if item["status"] == "failed":

                print("\nTool Error:", item)

    except Exception as error:

        print("Application error:", error)

    print("\n" + "-" * 60)