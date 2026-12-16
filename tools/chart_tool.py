import re
import math
from numbers import Real


# --------------------------------------------------
# 1. Format column names
# --------------------------------------------------

def format_label(column):

    return column.replace("_", " ").title()


# --------------------------------------------------
# 2. Detect chart requests
# --------------------------------------------------

def is_chart_requested(question):

    question = question.lower()

    keywords = [
        "chart",
        "graph",
        "plot",
        "visualize",
        "visualise",
        "visualization",
        "visualisation",
        "compare",
        "comparison",
        "trend",
        "distribution",
        "breakdown"
    ]

    return any(
        keyword in question
        for keyword in keywords
    )


# --------------------------------------------------
# 3. Detect numerical columns
# --------------------------------------------------

def is_numeric_column(rows, column):

    values = [
        row.get(column)
        for row in rows
        if row.get(column) is not None
    ]

    if not values:
        return False

    return all(
        isinstance(value, Real)
        and not isinstance(value, bool)
        and math.isfinite(value)
        for value in values
    )


# --------------------------------------------------
# 4. Detect identifier columns
# --------------------------------------------------

def is_identifier(column):

    column = column.lower()

    return (
        column == "id"
        or column.endswith("_id")
    )


# --------------------------------------------------
# 5. Identify chart columns
# --------------------------------------------------

def identify_columns(rows, columns):

    numeric_columns = []

    category_columns = []

    for column in columns:

        if is_identifier(column):
            continue

        if is_numeric_column(rows, column):

            numeric_columns.append(column)

        else:

            category_columns.append(column)

    return category_columns, numeric_columns


# --------------------------------------------------
# 6. Select appropriate chart type
# --------------------------------------------------

def select_chart_type(question, category_column):

    question = question.lower()

    if "pie chart" in question or "donut" in question:
        return "pie"

    if "line chart" in question or "line graph" in question:
        return "line"

    if "bar chart" in question or "bar graph" in question:
        return "bar"

    time_columns = [
        "month",
        "year",
        "date",
        "week",
        "quarter",
        "day"
    ]

    if any(
        word in category_column.lower()
        for word in time_columns
    ):

        return "line"

    if "trend" in question:
        return "line"

    if "distribution" in question:
        return "pie"

    return "bar"


# --------------------------------------------------
# 7. Generate SQL chart
# --------------------------------------------------

def generate_sql_chart(question, result):

    rows = result.get("rows", [])
    columns = result.get("columns", [])

    if result.get("truncated"):
        return None

    if len(rows) < 2:
        return None

    if len(rows) > 50:
        return None

    if not is_chart_requested(question):
        return None

    category_columns, numeric_columns = identify_columns(
        rows,
        columns
    )

    if not category_columns or not numeric_columns:
        return None

    category_column = category_columns[0]

    labels = [
        str(row.get(category_column, "Unknown"))
        for row in rows
    ]

    # Avoid ambiguous charts with repeated categories

    if len(set(labels)) != len(labels):
        return None

    chart_type = select_chart_type(
        question,
        category_column
    )

    # Prefer the metric explicitly requested by the user

    question_words = set(
        re.findall(r"\w+", question.lower())
    )

    def metric_score(column):

        column_words = set(
            column.lower().split("_")
        )

        return len(
            question_words.intersection(column_words)
        )

    numeric_columns.sort(
        key=metric_score,
        reverse=True
    )

    primary_metric = numeric_columns[0]

    # Limit series to metrics with compatible units

    def metric_unit(column):

        name = column.lower()

        if any(word in name for word in [
            "rate", "percentage", "percent"
        ]):
            return "Percentage"

        if any(word in name for word in [
            "time", "minutes", "duration"
        ]):
            return "Minutes"

        if "rating" in name:
            return "Rating"

        if "distance" in name:
            return "Kilometres"

        if any(word in name for word in [
            "revenue", "amount", "value"
        ]):
            return "Amount"

        if any(word in name for word in [
            "count", "orders", "deliveries",
            "customers", "couriers", "reviews"
        ]):
            return "Count"

        return name

    primary_unit = metric_unit(primary_metric)

    selected_metrics = [
        column
        for column in numeric_columns
        if metric_unit(column) == primary_unit
    ][:3]

    title = (
        f"{format_label(primary_metric)} "
        f"by {format_label(category_column)}"
    )

    # Pie chart

    if chart_type == "pie":

        values = [
            row.get(primary_metric)
            for row in rows
        ]

        valid_pie = (
            primary_unit in ["Count", "Amount"]
            and all(
                value is not None and value >= 0
                for value in values
            )
            and sum(values) > 0
        )

        if valid_pie:

            return {
                "type": "pie",
                "title": title,
                "labels": labels,
                "values": values
            }

        # Rates and averages should not be pie slices

        chart_type = "bar"

    # Bar chart or line chart

    series = []

    for column in selected_metrics:

        series.append({
            "name": format_label(column),
            "values": [
                row.get(column)
                for row in rows
            ]
        })

    return {
        "type": chart_type,
        "title": title,
        "x": labels,
        "series": series,
        "y_label": primary_unit
    }


# --------------------------------------------------
# 8. Extract charts from tool evidence
# --------------------------------------------------

def generate_charts_from_evidence(question, evidence):

    charts = []

    for item in evidence:

        if item.get("status") != "success":
            continue

        tool_name = item.get("tool")

        result = item.get("result", {})

        if tool_name == "analytics":

            chart = result.get("chart")

            if chart and chart not in charts:

                charts.append(chart)

        elif tool_name == "sql":

            chart = generate_sql_chart(
                question,
                result
            )

            if chart and chart not in charts:

                charts.append(chart)

    return charts