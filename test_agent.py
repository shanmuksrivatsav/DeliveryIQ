
from pprint import pprint

from workflow import ask_deliveryiq


print("=" * 65)
print("DeliveryIQ - AI Operations Intelligence Assistant")
print("=" * 65)

print("\nAsk any QuickDrop business question.")
print("Type 'exit' to stop.")


while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":

        print("Exiting DeliveryIQ.")
        break

    if not question:

        continue

    try:

        result = ask_deliveryiq(question)

        print("\n--- AGENT INTENT ---")

        print(result["intent"])

        print("\n--- EXECUTION PLAN ---")

        pprint(result["plan"])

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

        if result["error"]:

            print("\nError:", result["error"])

        for item in result["evidence"]:

            if item["status"] == "failed":

                print("\nTool Error:", item)

    except Exception as error:

        print("\nError:", error)

    print("\n" + "-" * 65)
