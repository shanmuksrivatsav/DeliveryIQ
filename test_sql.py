
import pandas as pd

from tools.sql_tool import answer_data_question


print("=" * 65)
print("DeliveryIQ - SQL Analytics Assistant")
print("=" * 65)

print("\nAsk questions about QuickDrop operational data.")
print("Type 'exit' to stop.\n")


while True:

    question = input("Question: ").strip()

    if question.lower() == "exit":

        print("\nExiting SQL Analytics Assistant.")

        break

    if not question:
        continue

    try:

        result = answer_data_question(question)

        if result["status"] == "success":

            print("\nGenerated SQL:\n")

            print(result["sql"])

            print("\nQuery Results:\n")

            df = pd.DataFrame(result["rows"])

            print(df.head(20).to_string(index=False))

            print(
                f"\nReturned rows: "
                f"{result['row_count']}"
            )

            if result["truncated"]:

                print("Warning: Results were truncated.")

            print("\nBusiness Answer:\n")

            print(result["answer"])

        else:

            print("\nError:")

            print(result["answer"])

            print(result.get("error", ""))

    except Exception as error:

        print(f"\nError: {error}")

    print("\n" + "-" * 65 + "\n")
