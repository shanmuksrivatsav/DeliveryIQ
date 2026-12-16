
import sqlite3
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "raw"

DATABASE_PATH = (
    BASE_DIR / "data" / "database" / "deliveryiq.db"
)

DATABASE_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

print("Creating DeliveryIQ database...")

# --------------------------------------------------
# 2. Database connection
# --------------------------------------------------

conn = sqlite3.connect(DATABASE_PATH)

conn.execute("PRAGMA foreign_keys = ON")

cursor = conn.cursor()

# --------------------------------------------------
# 3. Remove existing tables and views
# --------------------------------------------------

cursor.execute(
    "DROP VIEW IF EXISTS delivery_metrics"
)

tables = [
    "customer_feedback",
    "cancellations",
    "deliveries",
    "orders",
    "city_performance",
    "customers",
    "merchants",
    "couriers"
]

for table in tables:
    cursor.execute(f"DROP TABLE IF EXISTS {table}")

# --------------------------------------------------
# 4. Create database tables
# --------------------------------------------------

cursor.executescript("""

CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    city TEXT NOT NULL,
    customer_segment TEXT
);

CREATE TABLE merchants (
    merchant_id TEXT PRIMARY KEY,
    merchant_name TEXT NOT NULL,
    city TEXT NOT NULL,
    merchant_category TEXT,
    preparation_time REAL
);

CREATE TABLE couriers (
    courier_id TEXT PRIMARY KEY,
    city TEXT NOT NULL,
    vehicle_type TEXT,
    availability_status TEXT,
    experience_months INTEGER
);

CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,
    city TEXT NOT NULL,
    merchant_id TEXT NOT NULL,
    customer_id TEXT NOT NULL,
    order_date TEXT NOT NULL,
    order_status TEXT CHECK (
        order_status IN ('Delivered', 'Cancelled')
    ),
    order_amount REAL CHECK (order_amount >= 0),

    FOREIGN KEY (merchant_id)
        REFERENCES merchants(merchant_id),

    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
);

CREATE TABLE deliveries (
    delivery_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL UNIQUE,
    courier_id TEXT NOT NULL,
    assignment_time TEXT,
    pickup_time TEXT,
    delivery_time TEXT,
    estimated_time TEXT,
    distance_km REAL,
    preparation_minutes REAL,
    traffic_level TEXT,
    weather TEXT,

    FOREIGN KEY (order_id)
        REFERENCES orders(order_id),

    FOREIGN KEY (courier_id)
        REFERENCES couriers(courier_id)
);

CREATE TABLE cancellations (
    order_id TEXT PRIMARY KEY,
    cancellation_reason TEXT,
    cancelled_by TEXT,
    cancellation_time TEXT,

    FOREIGN KEY (order_id)
        REFERENCES orders(order_id)
);

CREATE TABLE customer_feedback (
    order_id TEXT PRIMARY KEY,
    rating INTEGER CHECK (rating BETWEEN 1 AND 5),
    feedback TEXT,
    feedback_category TEXT,

    FOREIGN KEY (order_id)
        REFERENCES orders(order_id)
);

CREATE TABLE city_performance (
    city TEXT PRIMARY KEY,
    total_orders INTEGER,
    completed_orders INTEGER,
    cancelled_orders INTEGER,
    avg_delivery_time REAL,
    cancellation_rate REAL,
    sla_breach_rate REAL
);

""")

print("Database tables created successfully.")

# --------------------------------------------------
# 5. Load CSV files
# --------------------------------------------------

load_order = [
    "customers",
    "merchants",
    "couriers",
    "orders",
    "deliveries",
    "cancellations",
    "customer_feedback",
    "city_performance"
]

print("\nLoading CSV files...")
print("-" * 50)

for table in load_order:

    file_path = DATA_DIR / f"{table}.csv"

    df = pd.read_csv(file_path)

    df.to_sql(
        table,
        conn,
        if_exists="append",
        index=False
    )

    print(f"{table:25} {len(df):>8} rows")

# --------------------------------------------------
# 6. Create indexes
# --------------------------------------------------

cursor.executescript("""

CREATE INDEX idx_orders_city
ON orders(city);

CREATE INDEX idx_orders_date
ON orders(order_date);

CREATE INDEX idx_orders_status
ON orders(order_status);

CREATE INDEX idx_orders_merchant
ON orders(merchant_id);

CREATE INDEX idx_orders_customer
ON orders(customer_id);

CREATE INDEX idx_deliveries_courier
ON deliveries(courier_id);

CREATE INDEX idx_cancellation_reason
ON cancellations(cancellation_reason);

""")

print("\nDatabase indexes created successfully.")

# --------------------------------------------------
# 7. Create analytical SQL view
# --------------------------------------------------

cursor.executescript("""

CREATE VIEW delivery_metrics AS

SELECT
    o.order_id,
    o.city,
    o.merchant_id,
    o.customer_id,
    o.order_date,
    o.order_amount,

    d.delivery_id,
    d.courier_id,
    d.assignment_time,
    d.pickup_time,
    d.delivery_time,
    d.estimated_time,
    d.distance_km,
    d.preparation_minutes,
    d.traffic_level,
    d.weather,

    ROUND(
        (JULIANDAY(d.delivery_time) -
         JULIANDAY(o.order_date)) * 1440,
        2
    ) AS delivery_minutes,

    ROUND(
        (JULIANDAY(d.assignment_time) -
         JULIANDAY(o.order_date)) * 1440,
        2
    ) AS assignment_minutes,

    ROUND(
        (JULIANDAY(d.pickup_time) -
         JULIANDAY(o.order_date)) * 1440,
        2
    ) AS pickup_minutes,

    ROUND(
        (JULIANDAY(d.delivery_time) -
         JULIANDAY(d.pickup_time)) * 1440,
        2
    ) AS travel_minutes,

    CASE
        WHEN JULIANDAY(d.delivery_time) >
             JULIANDAY(d.estimated_time)
        THEN 1
        ELSE 0
    END AS sla_breach,

    CAST(
        STRFTIME('%H', o.order_date)
        AS INTEGER
    ) AS order_hour,

    CASE
        WHEN CAST(
            STRFTIME('%H', o.order_date)
            AS INTEGER
        ) BETWEEN 12 AND 14
        OR CAST(
            STRFTIME('%H', o.order_date)
            AS INTEGER
        ) BETWEEN 18 AND 21
        THEN 'Peak'
        ELSE 'Non-Peak'
    END AS peak_period

FROM orders o

INNER JOIN deliveries d
    ON o.order_id = d.order_id

WHERE o.order_status = 'Delivered';

""")

print("Delivery metrics view created successfully.")

# --------------------------------------------------
# 8. Validate database integrity
# --------------------------------------------------

foreign_key_errors = cursor.execute(
    "PRAGMA foreign_key_check"
).fetchall()

assert len(foreign_key_errors) == 0, (
    "Foreign key validation failed."
)

integrity = cursor.execute(
    "PRAGMA integrity_check"
).fetchone()[0]

assert integrity == "ok", (
    "Database integrity check failed."
)

total_orders = cursor.execute(
    "SELECT COUNT(*) FROM orders"
).fetchone()[0]

total_deliveries = cursor.execute(
    "SELECT COUNT(*) FROM deliveries"
).fetchone()[0]

total_cancellations = cursor.execute(
    "SELECT COUNT(*) FROM cancellations"
).fetchone()[0]

assert total_orders == 50000

assert total_orders == (
    total_deliveries + total_cancellations
)

print("\nDatabase integrity validation passed.")

# --------------------------------------------------
# 9. Test SQL queries
# --------------------------------------------------

print("\nOverall Business KPIs:\n")

kpi_query = """

SELECT
    COUNT(*) AS total_orders,

    SUM(
        CASE WHEN order_status = 'Delivered'
        THEN 1 ELSE 0 END
    ) AS delivered_orders,

    SUM(
        CASE WHEN order_status = 'Cancelled'
        THEN 1 ELSE 0 END
    ) AS cancelled_orders,

    ROUND(
        100.0 * SUM(
            CASE WHEN order_status = 'Cancelled'
            THEN 1 ELSE 0 END
        ) / COUNT(*),
        2
    ) AS cancellation_rate

FROM orders;

"""

print(
    pd.read_sql_query(
        kpi_query,
        conn
    ).to_string(index=False)
)

print("\nCity-wise Delivery Performance:\n")

city_query = """

SELECT
    city,
    COUNT(*) AS delivered_orders,

    ROUND(
        AVG(delivery_minutes),
        2
    ) AS avg_delivery_time,

    ROUND(
        AVG(preparation_minutes),
        2
    ) AS avg_preparation_time,

    ROUND(
        AVG(assignment_minutes),
        2
    ) AS avg_assignment_time,

    ROUND(
        AVG(travel_minutes),
        2
    ) AS avg_travel_time,

    ROUND(
        AVG(sla_breach) * 100,
        2
    ) AS sla_breach_rate

FROM delivery_metrics

GROUP BY city

ORDER BY avg_delivery_time DESC;

"""

print(
    pd.read_sql_query(
        city_query,
        conn
    ).to_string(index=False)
)

# --------------------------------------------------
# 10. Save and close database
# --------------------------------------------------

conn.commit()
conn.close()

print("\nDatabase created successfully!")

print(f"Database location: {DATABASE_PATH}")
