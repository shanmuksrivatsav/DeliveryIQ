from tools.sql_tool import execute_sql


# --------------------------------------------------
# 1. Dashboard KPI cards
# --------------------------------------------------

def get_dashboard_kpis():

    order_result = execute_sql("""
        SELECT
            COUNT(*) AS total_orders,

            SUM(CASE
                WHEN order_status = 'Delivered'
                THEN 1 ELSE 0
            END) AS delivered_orders,

            SUM(CASE
                WHEN order_status = 'Cancelled'
                THEN 1 ELSE 0
            END) AS cancelled_orders,

            ROUND(
                100.0 * SUM(CASE
                    WHEN order_status = 'Cancelled'
                    THEN 1 ELSE 0
                END) / NULLIF(COUNT(*), 0), 2
            ) AS cancellation_rate,

            ROUND(
                100.0 * SUM(CASE
                    WHEN order_status = 'Delivered'
                    THEN 1 ELSE 0
                END) / NULLIF(COUNT(*), 0), 2
            ) AS completion_rate,

            COUNT(DISTINCT city) AS total_cities

        FROM orders
    """)

    delivery_result = execute_sql("""
        SELECT
            ROUND(AVG(delivery_minutes), 2)
                AS avg_delivery_time,

            ROUND(AVG(sla_breach) * 100, 2)
                AS sla_breach_rate,

            ROUND(AVG(preparation_minutes), 2)
                AS avg_preparation_time,

            ROUND(AVG(assignment_minutes), 2)
                AS avg_assignment_time

        FROM delivery_metrics
    """)

    feedback_result = execute_sql("""
        SELECT
            ROUND(AVG(rating), 2) AS avg_rating,
            COUNT(*) AS total_reviews
        FROM customer_feedback
    """)

    kpis = {
        **order_result["rows"][0],
        **delivery_result["rows"][0],
        **feedback_result["rows"][0]
    }

    return kpis


# --------------------------------------------------
# 2. City-wise operational performance
# --------------------------------------------------

def get_city_performance():

    result = execute_sql("""
        WITH order_summary AS (

            SELECT
                city,
                COUNT(*) AS total_orders,

                SUM(CASE
                    WHEN order_status = 'Delivered'
                    THEN 1 ELSE 0
                END) AS delivered_orders,

                SUM(CASE
                    WHEN order_status = 'Cancelled'
                    THEN 1 ELSE 0
                END) AS cancelled_orders,

                ROUND(
                    100.0 * SUM(CASE
                        WHEN order_status = 'Cancelled'
                        THEN 1 ELSE 0
                    END) / NULLIF(COUNT(*), 0), 2
                ) AS cancellation_rate

            FROM orders
            GROUP BY city
        ),

        delivery_summary AS (

            SELECT
                city,

                ROUND(AVG(delivery_minutes), 2)
                    AS avg_delivery_time,

                ROUND(AVG(sla_breach) * 100, 2)
                    AS sla_breach_rate

            FROM delivery_metrics
            GROUP BY city
        )

        SELECT
            o.city,
            o.total_orders,
            o.delivered_orders,
            o.cancelled_orders,
            o.cancellation_rate,
            d.avg_delivery_time,
            d.sla_breach_rate

        FROM order_summary o

        LEFT JOIN delivery_summary d
            ON o.city = d.city

        ORDER BY o.total_orders DESC
    """)

    return result["rows"]


# --------------------------------------------------
# 3. Monthly order trends
# --------------------------------------------------

def get_monthly_trends():

    result = execute_sql("""
        SELECT
            STRFTIME('%Y-%m', order_date) AS month,

            COUNT(*) AS total_orders,

            SUM(CASE
                WHEN order_status = 'Delivered'
                THEN 1 ELSE 0
            END) AS delivered_orders,

            SUM(CASE
                WHEN order_status = 'Cancelled'
                THEN 1 ELSE 0
            END) AS cancelled_orders,

            ROUND(
                100.0 * SUM(CASE
                    WHEN order_status = 'Cancelled'
                    THEN 1 ELSE 0
                END) / NULLIF(COUNT(*), 0), 2
            ) AS cancellation_rate

        FROM orders

        GROUP BY STRFTIME('%Y-%m', order_date)

        ORDER BY month
    """)

    return result["rows"]


# --------------------------------------------------
# 4. Cancellation reason distribution
# --------------------------------------------------

def get_cancellation_reasons():

    result = execute_sql("""
        SELECT
            cancellation_reason,
            COUNT(*) AS cancellation_count

        FROM cancellations

        GROUP BY cancellation_reason

        ORDER BY cancellation_count DESC
    """)

    return result["rows"]


# --------------------------------------------------
# 5. Delivery performance categories
# --------------------------------------------------

def get_delivery_categories():

    result = execute_sql("""
        SELECT
            CASE
                WHEN delivery_minutes <= 30
                    THEN 'Fast'

                WHEN delivery_minutes <= 40
                    THEN 'Standard'

                ELSE 'Delayed'

            END AS delivery_category,

            COUNT(*) AS delivery_count

        FROM delivery_metrics

        GROUP BY delivery_category
    """)

    return result["rows"]


# --------------------------------------------------
# 6. Customer feedback distribution
# --------------------------------------------------

def get_feedback_distribution():

    result = execute_sql("""
        SELECT
            feedback_category,
            COUNT(*) AS feedback_count,
            ROUND(AVG(rating), 2) AS avg_rating

        FROM customer_feedback

        GROUP BY feedback_category
    """)

    return result["rows"]


# --------------------------------------------------
# 7. Peak vs non-peak performance
# --------------------------------------------------

def get_peak_performance():

    result = execute_sql("""
        SELECT
            peak_period,

            COUNT(*) AS delivered_orders,

            ROUND(AVG(delivery_minutes), 2)
                AS avg_delivery_time,

            ROUND(AVG(assignment_minutes), 2)
                AS avg_assignment_time,

            ROUND(AVG(sla_breach) * 100, 2)
                AS sla_breach_rate

        FROM delivery_metrics

        GROUP BY peak_period
    """)

    return result["rows"]


# --------------------------------------------------
# 8. Complete dashboard response
# --------------------------------------------------

def get_dashboard_data():

    return {
        "kpis": get_dashboard_kpis(),
        "city_performance": get_city_performance(),
        "monthly_trends": get_monthly_trends(),
        "cancellation_reasons": get_cancellation_reasons(),
        "delivery_categories": get_delivery_categories(),
        "feedback_distribution": get_feedback_distribution(),
        "peak_performance": get_peak_performance()
    }