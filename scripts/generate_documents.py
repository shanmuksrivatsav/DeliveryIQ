
from pathlib import Path

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DOCUMENTS_DIR = (
    BASE_DIR / "knowledge_base" / "documents"
)

DOCUMENTS_DIR.mkdir(
    parents=True,
    exist_ok=True
)

# --------------------------------------------------
# 2. Document styles
# --------------------------------------------------

styles = getSampleStyleSheet()

styles["Title"].textColor = colors.HexColor("#17365D")
styles["Heading2"].textColor = colors.HexColor("#245B91")
styles["BodyText"].leading = 16

# --------------------------------------------------
# 3. Business knowledge documents
# --------------------------------------------------

documents = {

    "Business_Overview": {

        "Company Overview": (
            "QuickDrop is a fictional food and grocery "
            "delivery platform operating in Bangalore, "
            "Hyderabad, Chennai, Mumbai and Delhi. "
            "The platform connects customers, merchants "
            "and delivery couriers."
        ),

        "Business Objectives": (
            "QuickDrop aims to improve delivery reliability, "
            "reduce order cancellations, optimize courier "
            "availability, improve merchant performance "
            "and increase customer satisfaction."
        ),

        "Order Completion Rate": (
            "Order completion rate is calculated as "
            "delivered orders divided by total orders, "
            "multiplied by 100."
        ),

        "Cancellation Rate": (
            "Cancellation rate is calculated as cancelled "
            "orders divided by total orders, multiplied "
            "by 100. The operational target is a "
            "cancellation rate of 10 percent or lower."
        ),

        "Delivery Time": (
            "Delivery time is the total elapsed time "
            "between order placement and successful "
            "delivery to the customer. It includes "
            "preparation, pickup and travel time."
        ),

        "SLA Breach Rate": (
            "SLA breach rate is calculated as the number "
            "of delivered orders exceeding the delivery "
            "SLA divided by total delivered orders, "
            "multiplied by 100."
        ),

        "Revenue Definition": (
            "Delivered order value is the sum of order "
            "amounts for successfully delivered orders. "
            "This represents gross delivered order value, "
            "not QuickDrop's net revenue or profit."
        ),

        "Data and Reporting": (
            "Operational metrics must be calculated "
            "from the relevant datasets. Policy documents "
            "define business rules but must not be used "
            "as substitutes for actual operational data."
        )
    },

    "Delivery_SLA_Policy": {

        "Delivery SLA": (
            "QuickDrop's standard delivery SLA is "
            "40 minutes from the time an order is placed "
            "until the order is successfully delivered."
        ),

        "SLA Breach Definition": (
            "A delivery is classified as an SLA breach "
            "when its actual delivery duration exceeds "
            "40 minutes. A delivery completed in exactly "
            "40 minutes is considered within SLA."
        ),

        "Delivery Performance Categories": (
            "Fast deliveries are completed within "
            "30 minutes. Standard deliveries take more "
            "than 30 minutes but no more than 40 minutes. "
            "Delayed deliveries exceed 40 minutes."
        ),

        "SLA Performance Target": (
            "The target SLA breach rate is 15 percent "
            "or lower. Cities exceeding this threshold "
            "require operational review."
        ),

        "SLA Calculation Rules": (
            "Only successfully delivered orders are "
            "included when calculating average delivery "
            "time and SLA breach rate. Cancelled orders "
            "must be excluded from these calculations."
        ),

        "Delay Investigation": (
            "Delivery delays should be investigated "
            "using merchant preparation time, courier "
            "assignment time, travel duration, traffic, "
            "weather and peak-hour conditions."
        ),

        "Operational Recommendations": (
            "Operations teams should prioritize cities "
            "with high SLA breach rates and investigate "
            "the factors associated with delayed deliveries."
        )
    },

    "Cancellation_Policy": {

        "Cancellation Definition": (
            "An order is considered cancelled when it "
            "does not reach successful delivery and "
            "its final order status is Cancelled."
        ),

        "Cancellation Rate Target": (
            "QuickDrop aims to maintain a cancellation "
            "rate of 10 percent or lower across all cities."
        ),

        "Merchant Unavailable": (
            "Merchant unavailability occurs when a "
            "merchant cannot accept or fulfill an order. "
            "The responsible party is the merchant."
        ),

        "Courier Unavailable": (
            "Courier unavailability occurs when the "
            "platform cannot allocate an appropriate "
            "courier. The responsible party is the platform."
        ),

        "Customer Cancellation": (
            "Customer cancellation occurs when the "
            "customer requests cancellation of an order."
        ),

        "Payment Failure": (
            "Payment failure occurs when payment cannot "
            "be completed successfully. This category "
            "is attributed to the system."
        ),

        "Other Cancellation Reasons": (
            "Other cancellations include operational "
            "exceptions that do not fall under the "
            "standard cancellation categories."
        ),

        "Cancellation Investigation": (
            "Cancellation analysis should compare "
            "reason distributions, city-wise rates, "
            "merchant performance and peak-hour patterns. "
            "Reason percentages must use cancelled "
            "orders as their denominator."
        )
    },

    "Courier_Operations_Guidelines": {

        "Courier Responsibilities": (
            "Couriers are responsible for collecting "
            "orders from merchants and delivering them "
            "safely to customers."
        ),

        "Courier Assignment Time": (
            "Courier assignment time is the elapsed "
            "time between order placement and courier "
            "assignment. The target assignment time "
            "is five minutes or lower."
        ),

        "Courier Availability": (
            "Only active couriers should be assigned "
            "delivery orders. Inactive couriers should "
            "not receive new assignments."
        ),

        "Peak Hours": (
            "QuickDrop defines lunch peak hours as "
            "12 PM to 3 PM and dinner peak hours as "
            "6 PM to 10 PM. The ending times are excluded "
            "from the peak-hour intervals."
        ),

        "Courier Performance Metrics": (
            "Courier performance should be evaluated "
            "using completed deliveries, average "
            "assignment time, travel duration and "
            "SLA breach rates."
        ),

        "Courier Shortage Investigation": (
            "Potential courier shortages should be "
            "investigated using courier availability, "
            "assignment delays and cancellation reasons "
            "during peak and non-peak periods."
        ),

        "Operational Recommendations": (
            "Where supported by data, operations teams "
            "may increase peak-hour courier availability, "
            "improve assignment efficiency and review "
            "delivery coverage."
        )
    },

    "Merchant_Performance_Guidelines": {

        "Merchant Responsibilities": (
            "Merchants are responsible for accepting "
            "orders, preparing products and ensuring "
            "orders are ready for courier pickup."
        ),

        "Preparation Time Target": (
            "The target merchant preparation time "
            "is 15 minutes or lower."
        ),

        "Preparation Time Definition": (
            "Preparation time measures the duration "
            "required by a merchant to prepare an order. "
            "Order-level preparation_minutes should be "
            "used for historical performance analysis."
        ),

        "Pickup Coordination": (
            "Merchant preparation and courier assignment "
            "may occur simultaneously. Therefore, their "
            "durations should not automatically be added "
            "together when calculating total delivery time."
        ),

        "Merchant Performance Metrics": (
            "Merchant performance should be evaluated "
            "using order volume, average preparation "
            "time, merchant-related cancellations, "
            "delivery SLA breaches and customer ratings."
        ),

        "Underperforming Merchants": (
            "Merchants with average preparation times "
            "above 15 minutes should be reviewed. "
            "Order volumes and sample sizes should "
            "also be considered before drawing conclusions."
        ),

        "Operational Recommendations": (
            "Potential improvements include preparation "
            "process optimization, inventory availability "
            "checks and better coordination with couriers."
        )
    },

    "Customer_Experience_Guidelines": {

        "Customer Satisfaction Objective": (
            "QuickDrop aims to maintain an average "
            "customer rating of at least 4.0 out of 5."
        ),

        "Rating Categories": (
            "Ratings of 4 and 5 are classified as "
            "Positive. A rating of 3 is Neutral. "
            "Ratings of 1 and 2 are Negative."
        ),

        "Average Rating Calculation": (
            "Average customer rating is calculated "
            "using submitted customer ratings only. "
            "Orders without feedback must not be "
            "treated as zero-rated orders."
        ),

        "Customer Feedback Analysis": (
            "Customer feedback should be analyzed "
            "by city, merchant, rating category "
            "and delivery performance."
        ),

        "Delivery Delays and Satisfaction": (
            "Operations teams should investigate whether "
            "delayed deliveries are associated with "
            "lower customer ratings or negative feedback."
        ),

        "Customer Complaint Investigation": (
            "Customer complaints should be categorized "
            "and compared with relevant operational "
            "metrics to identify recurring service issues."
        ),

        "Interpretation Guidelines": (
            "Feedback represents customers who submitted "
            "reviews and may not represent all customers. "
            "An observed relationship between delivery "
            "delays and ratings does not independently "
            "establish causation."
        )
    },

    "City_Operations_Guidelines": {

        "City Operations": (
            "QuickDrop operates in Bangalore, Hyderabad, "
            "Chennai, Mumbai and Delhi. Each city may "
            "experience different operational conditions."
        ),

        "City Performance Metrics": (
            "City performance should be evaluated using "
            "total orders, delivered orders, cancellation "
            "rate, average delivery time, SLA breach rate "
            "and average customer rating."
        ),

        "Operational Targets": (
            "The standard targets are delivery within "
            "40 minutes, cancellation rate no greater "
            "than 10 percent, SLA breach rate no greater "
            "than 15 percent, merchant preparation time "
            "within 15 minutes and courier assignment "
            "time within five minutes."
        ),

        "City Comparison Guidelines": (
            "City comparisons must use consistent "
            "metric definitions and comparable time "
            "periods. Order volumes should be considered "
            "when interpreting performance differences."
        ),

        "Operational Investigation Workflow": (
            "First identify the underperforming metric. "
            "Next compare the city with platform-wide "
            "performance. Investigate preparation time, "
            "assignment time, travel time, traffic, "
            "weather and peak-hour conditions. "
            "Finally generate evidence-based recommendations."
        ),

        "Platform Benchmark Calculation": (
            "Platform-wide averages and rates must be "
            "calculated from the underlying orders or "
            "deliveries. Do not calculate an unweighted "
            "average of city-level rates when order "
            "volumes differ."
        ),

        "Evidence-Based Recommendations": (
            "Operational recommendations must be "
            "supported by calculated metrics. "
            "Potential contributors should be distinguished "
            "from proven root causes. Unsupported findings "
            "must not be presented as facts."
        ),

        "Data Privacy": (
            "QuickDrop is a fictional organization. "
            "The DeliveryIQ demonstration uses synthetic "
            "operational data and fictional policies. "
            "Real confidential employee or customer "
            "information must not be uploaded to "
            "unapproved external services."
        )
    }
}

# --------------------------------------------------
# 4. PDF generation function
# --------------------------------------------------

def create_pdf(document_name, sections):

    file_path = (
        DOCUMENTS_DIR / f"{document_name}.pdf"
    )

    pdf = SimpleDocTemplate(
        str(file_path),
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=45,
        bottomMargin=45
    )

    content = []

    content.append(
        Paragraph(
            "QuickDrop",
            styles["Title"]
        )
    )

    content.append(
        Paragraph(
            document_name.replace("_", " "),
            styles["Heading1"]
        )
    )

    content.append(
        Paragraph(
            "Version 1.0 | December 2026",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 8))

    content.append(
        Paragraph(
            "Fictional business document created "
            "for the DeliveryIQ capstone project.",
            styles["Italic"]
        )
    )

    content.append(Spacer(1, 16))

    for heading, description in sections.items():

        content.append(
            Paragraph(
                heading,
                styles["Heading2"]
            )
        )

        content.append(
            Paragraph(
                description,
                styles["BodyText"]
            )
        )

        content.append(Spacer(1, 10))

    pdf.build(content)

    print(f"Created: {file_path.name}")


# --------------------------------------------------
# 5. Generate all seven documents
# --------------------------------------------------

print("Generating QuickDrop knowledge documents...\n")

for document_name, sections in documents.items():

    create_pdf(
        document_name,
        sections
    )

print("\nAll seven knowledge documents generated.")

print(f"Documents saved to: {DOCUMENTS_DIR}")
