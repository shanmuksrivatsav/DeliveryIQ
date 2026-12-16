
from tools.rag_tool import answer_policy_question


print("=" * 65)
print("DeliveryIQ - Business Policy Assistant")
print("=" * 65)

print("\nAsk questions about QuickDrop business policies.")
print("Type 'exit' to stop.\n")


while True:

    question = input("Question: ").strip()

    if question.lower() == "exit":

        print("\nExiting DeliveryIQ Policy Assistant.")

        break

    if not question:
        continue

    try:

        result = answer_policy_question(question)

        print("\nAnswer:\n")

        print(result["answer"])

        print("\nRetrieved Sources:")

        for source in result["sources"]:

            print(f"- {source}")

    except Exception as error:

        print(f"\nError: {error}")

    print("\n" + "-" * 65 + "\n")
