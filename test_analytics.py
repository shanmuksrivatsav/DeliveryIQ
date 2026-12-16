
from pprint import pprint

from tools.analytics_tool import run_analysis


analysis_options = {
    "1": "delivery_delay",
    "2": "cancellation",
    "3": "courier",
    "4": "merchant",
    "5": "customer_experience"
}


print("=" * 65)
print("DeliveryIQ - Operational Investigation Assistant")
print("=" * 65)


while True:

    print("\nSelect an analysis:")

    print("1. Delivery Delay Investigation")
    print("2. Cancellation Investigation")
    print("3. Courier Performance")
    print("4. Merchant Performance")
    print("5. Customer Experience")
    print("6. Exit")

    choice = input("\nEnter choice: ").strip()

    if choice == "6":

        print("Exiting Analytics Assistant.")
        break

    if choice not in analysis_options:

        print("Invalid choice.")
        continue

    city = input("Enter city: ").strip()

    question = input(
        "Enter business question: "
    ).strip()

    try:

        result = run_analysis(
            question,
            city,
            analysis_options[choice]
        )

        print("\n" + "=" * 65)
        print("CALCULATED ANALYSIS")
        print("=" * 65)

        pprint(
            result["analysis"],
            sort_dicts=False
        )

        print("\n" + "=" * 65)
        print("AI GENERATED INSIGHTS")
        print("=" * 65)

        print(result["answer"])

        print("\n" + "=" * 65)
        print("CHART DATA")
        print("=" * 65)

        pprint(result["chart"])

    except Exception as error:

        print(f"\nError: {error}")
