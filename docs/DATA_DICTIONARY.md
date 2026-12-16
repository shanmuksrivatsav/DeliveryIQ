# DeliveryIQ — Data Dictionary

## 1. Dataset Overview

DeliveryIQ uses eight synthetic datasets representing QuickDrop's food and grocery delivery operations.

- Data period: December 1, 2025 to November 30, 2026
- Cities: Bangalore, Hyderabad, Chennai, Mumbai and Delhi
- Total orders: 50,000
- Storage format: CSV and SQLite
- Data generation: Python, NumPy and Pandas
- Random seed: 42

All records are fictional and generated for analytical and demonstration purposes.

## 2. Orders

**File:** `orders.csv`  
**Table:** `orders`  
**Records:** 50,000  
**Primary Key:** order_id

| Column | Data Type | Description |
|---|---|---|
| order_id | TEXT | Unique order identifier |
| city | TEXT | City where the order was placed |
| merchant_id | TEXT | Associated merchant identifier |
| customer_id | TEXT | Associated customer identifier |
| order_date | DATETIME | Order creation timestamp |
| order_status | TEXT | Delivered or Cancelled |
| order_amount | REAL | Total order value |

This table serves as the central operational dataset.

## 3. Deliveries

**File:** `deliveries.csv`  
**Table:** `deliveries`  
**Records:** 42,612  
**Primary Key:** delivery_id

| Column | Data Type | Description |
|---|---|---|
| delivery_id | TEXT | Unique delivery identifier |
| order_id | TEXT | Associated order identifier |
| courier_id | TEXT | Assigned courier identifier |
| assignment_time | DATETIME | Courier assignment timestamp |
| pickup_time | DATETIME | Order pickup timestamp |
| delivery_time | DATETIME | Actual delivery completion timestamp |
| estimated_time | DATETIME | Expected delivery deadline |
| distance_km | REAL | Delivery distance in kilometres |
| preparation_minutes | REAL | Merchant preparation duration |
| traffic_level | TEXT | Low, Medium or High |
| weather | TEXT | Clear, Rainy or Cloudy |

Each delivered order has one corresponding delivery record.

## 4. Cancellations

**File:** `cancellations.csv`  
**Table:** `cancellations`  
**Records:** 7,388  
**Primary Key:** order_id

| Column | Data Type | Description |
|---|---|---|
| order_id | TEXT | Cancelled order identifier |
| cancellation_reason | TEXT | Reason for cancellation |
| cancelled_by | TEXT | Responsible party or system |
| cancellation_time | DATETIME | Cancellation timestamp |

Cancellation reasons include merchant unavailability, courier unavailability, customer cancellation, payment failure and other reasons.

## 5. Couriers

**File:** `couriers.csv`  
**Table:** `couriers`  
**Records:** 500  
**Primary Key:** courier_id

| Column | Data Type | Description |
|---|---|---|
| courier_id | TEXT | Unique courier identifier |
| city | TEXT | Courier's assigned city |
| vehicle_type | TEXT | Bike, Scooter, Bicycle or Electric Bike |
| availability_status | TEXT | Active or Inactive |
| experience_months | INTEGER | Courier experience in months |

Availability represents a snapshot and should not be interpreted as historical courier availability.

## 6. Merchants

**File:** `merchants.csv`  
**Table:** `merchants`  
**Records:** 250  
**Primary Key:** merchant_id

| Column | Data Type | Description |
|---|---|---|
| merchant_id | TEXT | Unique merchant identifier |
| merchant_name | TEXT | Fictional merchant name |
| city | TEXT | Merchant operating city |
| merchant_category | TEXT | Food or grocery business category |
| preparation_time | REAL | Baseline merchant preparation time |

Actual order-level preparation duration is available in the deliveries table.

## 7. Customers

**File:** `customers.csv`  
**Table:** `customers`  
**Records:** 10,000  
**Primary Key:** customer_id

| Column | Data Type | Description |
|---|---|---|
| customer_id | TEXT | Unique customer identifier |
| customer_name | TEXT | Fictional customer name |
| city | TEXT | Customer's associated city |
| customer_segment | TEXT | Regular, Premium or Occasional |

## 8. Customer Feedback

**File:** `customer_feedback.csv`  
**Table:** `customer_feedback`  
**Records:** 27,874  
**Primary Key:** order_id

| Column | Data Type | Description |
|---|---|---|
| order_id | TEXT | Associated delivered order |
| rating | INTEGER | Customer rating from 1 to 5 |
| feedback | TEXT | Synthetic customer feedback |
| feedback_category | TEXT | Positive, Neutral or Negative |

Feedback categories:

- Positive: Ratings 4 and 5
- Neutral: Rating 3
- Negative: Ratings 1 and 2

Not every delivered order contains customer feedback.

## 9. City Performance

**File:** `city_performance.csv`  
**Table:** `city_performance`  
**Records:** 5  
**Primary Key:** city

| Column | Data Type | Description |
|---|---|---|
| city | TEXT | City name |
| total_orders | INTEGER | Total orders placed |
| completed_orders | INTEGER | Successfully delivered orders |
| cancelled_orders | INTEGER | Cancelled orders |
| avg_delivery_time | REAL | Average delivery duration in minutes |
| cancellation_rate | REAL | Percentage of cancelled orders |
| sla_breach_rate | REAL | Percentage of delivered orders exceeding SLA |

This table contains precomputed city-level metrics for the complete dataset period. Date-specific analysis should use the underlying transactional tables.

## 10. Database Relationships

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    MERCHANTS ||--o{ ORDERS : receives
    ORDERS ||--o| DELIVERIES : fulfilled_by
    ORDERS ||--o| CANCELLATIONS : cancelled_as
    ORDERS ||--o| CUSTOMER_FEEDBACK : receives
    COURIERS ||--o{ DELIVERIES : completes
```

The city_performance table is an independent aggregated summary table.

## 11. Delivery Metrics View

The `delivery_metrics` view combines orders and deliveries to simplify operational analytics.

It contains delivered orders only and provides the following derived columns:

| Column | Calculation |
|---|---|
| delivery_minutes | Delivery time minus order creation time |
| assignment_minutes | Assignment time minus order creation time |
| pickup_minutes | Pickup time minus order creation time |
| travel_minutes | Delivery time minus pickup time |
| sla_breach | 1 if delivery exceeds estimated deadline, otherwise 0 |
| order_hour | Hour extracted from order creation timestamp |
| peak_period | Peak or Non-Peak classification |

All calculated durations are expressed in minutes.

Merchant preparation and courier assignment may occur concurrently. Therefore, these durations should not be directly added together to calculate total delivery time.

Total delivery duration equals pickup duration plus travel duration.

## 12. Business KPI Definitions

| KPI | Calculation |
|---|---|
| Total Orders | Count of all orders |
| Delivered Orders | Count of orders with Delivered status |
| Cancelled Orders | Count of orders with Cancelled status |
| Completion Rate | Delivered Orders / Total Orders × 100 |
| Cancellation Rate | Cancelled Orders / Total Orders × 100 |
| Average Delivery Time | Average delivery duration of delivered orders |
| SLA Breach Rate | SLA-breached deliveries / Delivered Orders × 100 |
| Average Preparation Time | Average preparation duration of delivered orders |
| Average Assignment Time | Average courier assignment duration |
| Average Customer Rating | Average rating across submitted reviews |
| Negative Feedback Rate | Negative Reviews / Total Reviews × 100 |
| Cancellation Reason Percentage | Reason-specific cancellations / Total Cancellations × 100 |
| Delivered Order Value | Sum of order amounts for delivered orders |

Delivered order value does not represent net revenue or profit.

Platform-wide averages and rates are calculated from underlying records rather than taking an unweighted average of city-level metrics.

## 13. Business Policy Thresholds

| Metric | Target |
|---|---|
| Delivery SLA | Within 40 minutes |
| Cancellation Rate | At most 10% |
| Merchant Preparation Time | At most 15 minutes |
| Courier Assignment Time | At most 5 minutes |
| SLA Breach Rate | At most 15% |
| Average Customer Rating | At least 4 out of 5 |

These thresholds are defined in the fictional QuickDrop business policy documents.

## 14. Operational Classifications

### Delivery Categories

| Category | Duration |
|---|---|
| Fast | Up to 30 minutes |
| Standard | Above 30 and up to 40 minutes |
| Delayed | Above 40 minutes |

### Peak Periods

| Period | Time |
|---|---|
| Lunch Peak | 12:00 PM to before 3:00 PM |
| Dinner Peak | 6:00 PM to before 10:00 PM |
| Non-Peak | All remaining hours |

## 15. Data Quality and Integrity

The generated database maintains the following conditions:

- Unique primary keys.
- Valid foreign key relationships.
- Non-negative order amounts.
- Customer ratings between 1 and 5.
- Valid order status values.
- One delivery record per delivered order.
- One cancellation record per cancelled order.
- Customer feedback associated with delivered orders.
- Consistent city relationships between associated entities.
- Successful SQLite integrity and foreign key checks.

### Record Reconciliation

Total Orders = Delivered Orders + Cancelled Orders

50,000 = 42,612 + 7,388

## 16. City-Level Performance Summary

| City | Total Orders | Delivered | Cancelled | Cancellation Rate | Avg. Delivery Time | SLA Breach Rate |
|---|---:|---:|---:|---:|---:|---:|
| Bangalore | 12,528 | 10,127 | 2,401 | 19.17% | 52.32 min | 93.46% |
| Hyderabad | 9,991 | 8,703 | 1,288 | 12.89% | 39.23 min | 44.80% |
| Chennai | 7,413 | 6,783 | 630 | 8.50% | 34.33 min | 23.03% |
| Mumbai | 11,105 | 9,442 | 1,663 | 14.98% | 48.48 min | 84.72% |
| Delhi | 8,963 | 7,557 | 1,406 | 15.69% | 43.89 min | 66.67% |

## 17. Data Limitations

- All datasets are synthetically generated.
- Operational patterns are intentionally simulated for analytical investigations.
- Customer feedback is available for only a subset of delivered orders.
- Courier availability is a snapshot rather than a historical record.
- Observed relationships do not establish causation.
- City performance aggregates represent the complete dataset period.
- The dataset is static and does not represent live delivery operations.