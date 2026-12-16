
from pathlib import Path
import random
import numpy as np
import pandas as pd

# --------------------------------------------------
# 1. Configuration
# --------------------------------------------------

random.seed(42)
np.random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

DATA_DIR.mkdir(parents=True, exist_ok=True)

NUM_ORDERS = 50000
NUM_CUSTOMERS = 10000
NUM_MERCHANTS = 250
NUM_COURIERS = 500

SLA_MINUTES = 40

CITIES = [
    "Bangalore",
    "Hyderabad",
    "Chennai",
    "Mumbai",
    "Delhi"
]

CITY_CONFIG = {
    "Bangalore": {
        "cancel_rate": 0.18,
        "prep_time": 19,
        "travel_time": 25
    },
    "Hyderabad": {
        "cancel_rate": 0.12,
        "prep_time": 14,
        "travel_time": 19
    },
    "Chennai": {
        "cancel_rate": 0.07,
        "prep_time": 11,
        "travel_time": 17
    },
    "Mumbai": {
        "cancel_rate": 0.14,
        "prep_time": 15,
        "travel_time": 24
    },
    "Delhi": {
        "cancel_rate": 0.15,
        "prep_time": 16,
        "travel_time": 22
    }
}

print("Starting QuickDrop data generation...")

# --------------------------------------------------
# 2. Generate Customers
# --------------------------------------------------

customers = []

for i in range(1, NUM_CUSTOMERS + 1):

    city = random.choice(CITIES)

    customers.append({
        "customer_id": f"CUST{i:05d}",
        "customer_name": f"Customer {i}",
        "city": city,
        "customer_segment": random.choices(
            ["Regular", "Premium", "Occasional"],
            weights=[60, 20, 20]
        )[0]
    })

customers_df = pd.DataFrame(customers)

# --------------------------------------------------
# 3. Generate Merchants
# --------------------------------------------------

merchants = []

categories = [
    "Fast Food",
    "South Indian",
    "North Indian",
    "Chinese",
    "Cafe",
    "Grocery",
    "Bakery"
]

for i in range(1, NUM_MERCHANTS + 1):

    city = CITIES[(i - 1) % len(CITIES)]

    prep_time = max(
        5,
        round(np.random.normal(
            CITY_CONFIG[city]["prep_time"], 3
        ), 2)
    )

    merchants.append({
        "merchant_id": f"MER{i:04d}",
        "merchant_name": f"QuickDrop Merchant {i}",
        "city": city,
        "merchant_category": random.choice(categories),
        "preparation_time": prep_time
    })

merchants_df = pd.DataFrame(merchants)

# --------------------------------------------------
# 4. Generate Couriers
# --------------------------------------------------

couriers = []

for i in range(1, NUM_COURIERS + 1):

    city = CITIES[(i - 1) % len(CITIES)]

    couriers.append({
        "courier_id": f"COUR{i:04d}",
        "city": city,
        "vehicle_type": random.choices(
            ["Bike", "Scooter", "Bicycle", "Electric Bike"],
            weights=[45, 30, 10, 15]
        )[0],
        "availability_status": random.choices(
            ["Active", "Inactive"],
            weights=[90, 10]
        )[0],
        "experience_months": random.randint(1, 60)
    })

couriers_df = pd.DataFrame(couriers)

# --------------------------------------------------
# 5. Group entities by city
# --------------------------------------------------

customers_by_city = {}
merchants_by_city = {}
couriers_by_city = {}

for city in CITIES:

    customers_by_city[city] = customers_df[
        customers_df["city"] == city
    ].to_dict("records")

    merchants_by_city[city] = merchants_df[
        merchants_df["city"] == city
    ].to_dict("records")

    couriers_by_city[city] = couriers_df[
        (couriers_df["city"] == city) &
        (couriers_df["availability_status"] == "Active")
    ].to_dict("records")

# --------------------------------------------------
# 6. Generate Operational Data
# --------------------------------------------------

orders = []
deliveries = []
cancellations = []
feedback = []

start_date = pd.Timestamp("2025-12-01")
end_date = pd.Timestamp("2026-12-01")

total_seconds = int(
    (end_date - start_date).total_seconds()
)

cancellation_reasons = [
    "Merchant unavailable",
    "Courier unavailable",
    "Customer cancellation",
    "Payment failure",
    "Other"
]

reason_weights = {
    "Bangalore": [40, 30, 15, 10, 5],
    "Hyderabad": [30, 25, 25, 15, 5],
    "Chennai": [20, 20, 35, 20, 5],
    "Mumbai": [25, 35, 20, 15, 5],
    "Delhi": [25, 40, 20, 10, 5]
}

cancelled_by_map = {
    "Merchant unavailable": "Merchant",
    "Courier unavailable": "Platform",
    "Customer cancellation": "Customer",
    "Payment failure": "System",
    "Other": "Platform"
}

for i in range(1, NUM_ORDERS + 1):

    order_id = f"ORD{i:06d}"

    city = random.choices(
        CITIES,
        weights=[25, 20, 15, 22, 18]
    )[0]

    customer = random.choice(customers_by_city[city])
    merchant = random.choice(merchants_by_city[city])

    order_date = start_date + pd.Timedelta(
        seconds=random.randrange(total_seconds)
    )

    hour = order_date.hour

    peak_hour = (
        12 <= hour < 15 or
        18 <= hour < 22
    )

    cancel_probability = CITY_CONFIG[city]["cancel_rate"]

    if peak_hour:
        cancel_probability += 0.03

    if random.random() < cancel_probability:
        order_status = "Cancelled"
    else:
        order_status = "Delivered"

    order_amount = round(
        np.clip(np.random.gamma(3, 180), 100, 3000),
        2
    )

    orders.append({
        "order_id": order_id,
        "city": city,
        "merchant_id": merchant["merchant_id"],
        "customer_id": customer["customer_id"],
        "order_date": order_date,
        "order_status": order_status,
        "order_amount": order_amount
    })

    # ----------------------------------------------
    # Cancelled orders
    # ----------------------------------------------

    if order_status == "Cancelled":

        reason = random.choices(
            cancellation_reasons,
            weights=reason_weights[city]
        )[0]

        cancellation_time = order_date + pd.Timedelta(
            minutes=random.randint(1, 25)
        )

        cancellations.append({
            "order_id": order_id,
            "cancellation_reason": reason,
            "cancelled_by": cancelled_by_map[reason],
            "cancellation_time": cancellation_time
        })

        continue

    # ----------------------------------------------
    # Delivered orders
    # ----------------------------------------------

    courier = random.choice(couriers_by_city[city])

    if city == "Bangalore":
        traffic_weights = [15, 35, 50]
    else:
        traffic_weights = [35, 45, 20]

    traffic = random.choices(
        ["Low", "Medium", "High"],
        weights=traffic_weights
    )[0]

    if city == "Mumbai" and order_date.month in [6, 7, 8, 9]:
        weather_weights = [40, 50, 10]
    else:
        weather_weights = [75, 15, 10]

    weather = random.choices(
        ["Clear", "Rainy", "Cloudy"],
        weights=weather_weights
    )[0]

    distance = round(
        np.clip(
            np.random.normal(
                6.5 if city == "Mumbai" else 4.5,
                2
            ),
            0.5,
            15
        ),
        2
    )

    preparation_minutes = max(
        5,
        round(np.random.normal(
            merchant["preparation_time"], 3
        ), 2)
    )

    if peak_hour:
        preparation_minutes += 3

    assignment_minutes = random.randint(1, 5)

    if city == "Delhi" and peak_hour:
        assignment_minutes += random.randint(5, 12)

    travel_minutes = (
        CITY_CONFIG[city]["travel_time"]
        + (distance - 4.5) * 1.5
        + np.random.normal(0, 4)
    )

    if traffic == "High":
        travel_minutes += 8
    elif traffic == "Medium":
        travel_minutes += 3

    if weather == "Rainy":
        travel_minutes += 7

    if peak_hour:
        travel_minutes += 4

    travel_minutes = max(5, round(travel_minutes, 2))

    assignment_time = order_date + pd.Timedelta(
        minutes=assignment_minutes
    )

    # Merchant preparation and courier assignment
    # can happen simultaneously.
    pickup_time = order_date + pd.Timedelta(
        minutes=max(
            preparation_minutes,
            assignment_minutes
        )
    )

    delivery_time = pickup_time + pd.Timedelta(
        minutes=travel_minutes
    )

    estimated_time = order_date + pd.Timedelta(
        minutes=SLA_MINUTES
    )

    actual_delivery_minutes = (
        delivery_time - order_date
    ).total_seconds() / 60

    deliveries.append({
        "delivery_id": f"DEL{i:06d}",
        "order_id": order_id,
        "courier_id": courier["courier_id"],
        "assignment_time": assignment_time,
        "pickup_time": pickup_time,
        "delivery_time": delivery_time,
        "estimated_time": estimated_time,
        "distance_km": distance,
        "preparation_minutes": round(preparation_minutes, 2),
        "traffic_level": traffic,
        "weather": weather
    })

    # ----------------------------------------------
    # Customer feedback
    # ----------------------------------------------

    if random.random() < 0.65:

        if actual_delivery_minutes <= 30:

            rating = random.choices(
                [1, 2, 3, 4, 5],
                weights=[1, 2, 7, 30, 60]
            )[0]

        elif actual_delivery_minutes <= SLA_MINUTES:

            rating = random.choices(
                [1, 2, 3, 4, 5],
                weights=[3, 5, 17, 40, 35]
            )[0]

        else:

            rating = random.choices(
                [1, 2, 3, 4, 5],
                weights=[25, 30, 25, 15, 5]
            )[0]

        if rating >= 4:

            feedback_category = "Positive"

            feedback_text = random.choice([
                "Excellent delivery service",
                "Good experience",
                "Satisfied with the order"
            ])

        elif rating == 3:

            feedback_category = "Neutral"

            feedback_text = random.choice([
                "Average delivery experience",
                "Service could be improved"
            ])

        else:

            feedback_category = "Negative"

            if actual_delivery_minutes > SLA_MINUTES:
                feedback_text = "Delivery was delayed"
            else:
                feedback_text = "Unsatisfactory experience"

        feedback.append({
            "order_id": order_id,
            "rating": rating,
            "feedback": feedback_text,
            "feedback_category": feedback_category
        })

# --------------------------------------------------
# 7. Convert lists into DataFrames
# --------------------------------------------------

orders_df = pd.DataFrame(orders)
deliveries_df = pd.DataFrame(deliveries)
cancellations_df = pd.DataFrame(cancellations)
feedback_df = pd.DataFrame(feedback)

# --------------------------------------------------
# 8. Calculate City Performance
# --------------------------------------------------

delivery_analysis = deliveries_df.merge(
    orders_df[["order_id", "city", "order_date"]],
    on="order_id"
)

delivery_analysis["delivery_minutes"] = (
    delivery_analysis["delivery_time"] -
    delivery_analysis["order_date"]
).dt.total_seconds() / 60

delivery_analysis["sla_breach"] = (
    delivery_analysis["delivery_time"] >
    delivery_analysis["estimated_time"]
).astype(int)

city_performance = []

for city in CITIES:

    city_orders = orders_df[
        orders_df["city"] == city
    ]

    city_deliveries = delivery_analysis[
        delivery_analysis["city"] == city
    ]

    total_orders = len(city_orders)

    completed_orders = (
        city_orders["order_status"] == "Delivered"
    ).sum()

    cancelled_orders = (
        city_orders["order_status"] == "Cancelled"
    ).sum()

    cancellation_rate = (
        cancelled_orders / total_orders
    ) * 100

    avg_delivery_time = city_deliveries[
        "delivery_minutes"
    ].mean()

    sla_breach_rate = (
        city_deliveries["sla_breach"].mean() * 100
    )

    city_performance.append({
        "city": city,
        "total_orders": total_orders,
        "completed_orders": completed_orders,
        "cancelled_orders": cancelled_orders,
        "avg_delivery_time": round(avg_delivery_time, 2),
        "cancellation_rate": round(cancellation_rate, 2),
        "sla_breach_rate": round(sla_breach_rate, 2)
    })

city_performance_df = pd.DataFrame(city_performance)

# --------------------------------------------------
# 9. Validate Data Integrity
# --------------------------------------------------

assert orders_df["order_id"].is_unique

assert deliveries_df["delivery_id"].is_unique
assert deliveries_df["order_id"].is_unique
assert cancellations_df["order_id"].is_unique
assert feedback_df["order_id"].is_unique

assert orders_df["customer_id"].isin(
    customers_df["customer_id"]
).all()

assert orders_df["merchant_id"].isin(
    merchants_df["merchant_id"]
).all()

assert deliveries_df["courier_id"].isin(
    couriers_df["courier_id"]
).all()

delivered_ids = set(
    orders_df.loc[
        orders_df["order_status"] == "Delivered",
        "order_id"
    ]
)

cancelled_ids = set(
    orders_df.loc[
        orders_df["order_status"] == "Cancelled",
        "order_id"
    ]
)

assert set(deliveries_df["order_id"]) == delivered_ids
assert set(cancellations_df["order_id"]) == cancelled_ids

assert set(feedback_df["order_id"]).issubset(
    delivered_ids
)

assert len(deliveries_df) + len(cancellations_df) == NUM_ORDERS

assert (
    deliveries_df["assignment_time"] <=
    deliveries_df["pickup_time"]
).all()

assert (
    deliveries_df["pickup_time"] <
    deliveries_df["delivery_time"]
).all()

print("\nData integrity validation passed.")

# --------------------------------------------------
# 10. Save all CSV files
# --------------------------------------------------

datasets = {
    "orders": orders_df,
    "deliveries": deliveries_df,
    "cancellations": cancellations_df,
    "couriers": couriers_df,
    "merchants": merchants_df,
    "customers": customers_df,
    "city_performance": city_performance_df,
    "customer_feedback": feedback_df
}

print("\nGenerated Datasets")
print("-" * 55)

for name, df in datasets.items():

    file_path = DATA_DIR / f"{name}.csv"

    df.to_csv(file_path, index=False)

    print(
        f"{name + '.csv':25} "
        f"Rows: {len(df):6} | "
        f"Columns: {len(df.columns)}"
    )

print("-" * 55)

print("\nCity Performance Summary:\n")

print(city_performance_df.to_string(index=False))

print("\nAll datasets generated successfully!")

print(f"\nFiles saved to: {DATA_DIR}")
