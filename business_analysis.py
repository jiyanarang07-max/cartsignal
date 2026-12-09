
import pandas as pd
import sys

# SECTION 1: Load the cleaned dataset

input_file = (
    sys.argv[1]
    if len(sys.argv) > 1
    else "checkouts_cleaned.csv"
)

df = pd.read_csv(input_file)

print("CARTSIGNAL - BUSINESS ANALYSIS V2")
print("=" * 50)

# Helper function to calculate percentages safely

def percentage(numerator, denominator):
    if denominator == 0:
        return float("nan")
    return round(numerator / denominator * 100, 2)


# SECTION 2: Classify checkout outcomes

total = len(df)

confirmed = df[df["status"] == "Success"]

abandoned = df[df["status"] == "Abandoned"]

failed = df[df["status"] == "Failed"]

delivered = df[df["order_status"] == "Delivered"]

cancelled = df[df["order_status"] == "Cancelled"]

rto = df[df["order_status"] == "RTO"]

shipped = df[
    df["order_status"].isin(["Delivered", "RTO"])
]


# SECTION 3: Overall business metrics

conversion_rate = percentage(len(confirmed), total)

abandonment_rate = percentage(len(abandoned), total)

delivery_rate = percentage(
    len(delivered), len(confirmed)
)

rto_rate = percentage(len(rto), len(shipped))

cancellation_rate = percentage(
    len(cancelled), len(confirmed)
)

print("\nOVERALL BUSINESS METRICS")
print("-" * 40)

print("Total checkout sessions:", total)
print("Confirmed orders:", len(confirmed))
print("Abandoned checkouts:", len(abandoned))
print("Failed checkouts:", len(failed))

print("Checkout conversion rate:", conversion_rate, "%")
print("Checkout abandonment rate:", abandonment_rate, "%")


# SECTION 4: Order fulfilment metrics

print("\nORDER FULFILMENT METRICS")
print("-" * 40)

print("Delivered orders:", len(delivered))
print("Cancelled orders:", len(cancelled))
print("RTO orders:", len(rto))
print("Shipped orders:", len(shipped))

print("Delivery rate:", delivery_rate, "%")
print("Cancellation rate:", cancellation_rate, "%")
print("RTO rate:", rto_rate, "%")


# SECTION 5: Online payment performance

online_attempts = df[
    (df["payment_method"].isin(["UPI", "Card"])) &
    (df["payment_attempted"] == "Yes")
]

online_failures = online_attempts[
    online_attempts["status"] == "Failed"
]

online_failure_rate = percentage(
    len(online_failures),
    len(online_attempts)
)

print("\nONLINE PAYMENT PERFORMANCE")
print("-" * 40)

print("Online payment attempts:", len(online_attempts))
print("Online payment failures:", len(online_failures))
print("Online failure rate:", online_failure_rate, "%")


# SECTION 6: COD confirmation performance

cod_attempts = df[
    (df["payment_method"] == "COD") &
    (df["cod_confirmation_attempted"] == "Yes")
]

cod_failures = cod_attempts[
    cod_attempts["status"] == "Failed"
]

cod_failure_rate = percentage(
    len(cod_failures),
    len(cod_attempts)
)

print("\nCOD CONFIRMATION PERFORMANCE")
print("-" * 40)

print("COD confirmation attempts:", len(cod_attempts))
print("COD confirmation failures:", len(cod_failures))
print("COD failure rate:", cod_failure_rate, "%")


# SECTION 7: Financial analysis

abandoned_value = abandoned["cart_value"].sum()

online_failure_value = (
    online_failures["cart_value"].sum()
)

cod_failure_value = (
    cod_failures["cart_value"].sum()
)

cart_value_at_risk = (
    abandoned_value
    + online_failure_value
    + cod_failure_value
)

cancelled_value = cancelled["cart_value"].sum()

rto_value = rto["cart_value"].sum()

fulfilment_value_at_risk = (
    cancelled_value + rto_value
)

confirmed_order_value = confirmed["cart_value"].sum()

fulfilled_order_value = delivered["cart_value"].sum()

print("\nFINANCIAL ANALYSIS")
print("-" * 40)

print(f"Abandoned cart value: INR {abandoned_value:,.2f}")

print(f"Online payment failure value: INR {online_failure_value:,.2f}")

print(f"COD confirmation failure value: INR {cod_failure_value:,.2f}")

print(f"Total cart value at risk: INR {cart_value_at_risk:,.2f}")

print(f"Cancelled order value: INR {cancelled_value:,.2f}")

print(f"RTO order value: INR {rto_value:,.2f}")

print(f"Fulfilment value at risk: INR {fulfilment_value_at_risk:,.2f}")

print(f"Confirmed order value: INR {confirmed_order_value:,.2f}")

print(f"Fulfilled order value: INR {fulfilled_order_value:,.2f}")


# SECTION 8: Estimated recoverable order value

# Illustrative scenario assumption, not measured recovery
recovery_rate = 0.10

estimated_recoverable_value = (
    cart_value_at_risk * recovery_rate
)

print("\nRECOVERY SCENARIO")
print("-" * 40)

print(f"Assumed recovery rate: {recovery_rate * 100}%")

print(f"Estimated recoverable order value: INR {estimated_recoverable_value:,.2f}")


# SECTION 9: Outlier sensitivity analysis

normal_records = df[
    df["is_high_value_outlier"] == False
]

normal_unsuccessful = normal_records[
    normal_records["status"] != "Success"
]

risk_without_outliers = (
    normal_unsuccessful["cart_value"].sum()
)

outlier_impact = (
    cart_value_at_risk - risk_without_outliers
)

print("\nOUTLIER SENSITIVITY ANALYSIS")
print("-" * 40)

print("Total records:", len(df))

print("Records excluding outliers:", len(normal_records))

print(f"Cart value at risk with outliers: INR {cart_value_at_risk:,.2f}")

print(f"Cart value at risk without outliers: INR {risk_without_outliers:,.2f}")

print(f"Difference due to outliers: INR {outlier_impact:,.2f}")


# SECTION 10: COD vs prepaid performance

df["payment_type"] = df["payment_method"].map({
    "COD": "COD",
    "UPI": "Prepaid",
    "Card": "Prepaid"
})

payment_comparison = []

for payment_type, group in df.groupby("payment_type"):

    total_sessions = len(group)

    confirmed_orders = group[
        group["status"] == "Success"
    ]

    delivered_orders = group[
        group["order_status"] == "Delivered"
    ]

    cancelled_orders = group[
        group["order_status"] == "Cancelled"
    ]

    rto_orders = group[
        group["order_status"] == "RTO"
    ]

    shipped_orders = group[
        group["order_status"].isin(
            ["Delivered", "RTO"]
        )
    ]

    payment_comparison.append({

        "payment_type": payment_type,

        "total_sessions": total_sessions,

        "confirmed_orders": len(confirmed_orders),

        "delivered_orders": len(delivered_orders),

        "cancelled_orders": len(cancelled_orders),

        "rto_orders": len(rto_orders),

        "conversion_rate": percentage(
            len(confirmed_orders),
            total_sessions
        ),

        "delivery_rate": percentage(
            len(delivered_orders),
            len(confirmed_orders)
        ),

        "cancellation_rate": percentage(
            len(cancelled_orders),
            len(confirmed_orders)
        ),

        "rto_rate": percentage(
            len(rto_orders),
            len(shipped_orders)
        ),

        "checkout_to_delivery_rate": percentage(
            len(delivered_orders),
            total_sessions
        ),

        "fulfilled_order_value":
            delivered_orders["cart_value"].sum(),

        "fulfilment_value_at_risk":
            cancelled_orders["cart_value"].sum()
            + rto_orders["cart_value"].sum()
    })

comparison_df = pd.DataFrame(payment_comparison)

print("\nCOD VS PREPAID PERFORMANCE")
print("-" * 40)

print(
    comparison_df.set_index(
        "payment_type"
    ).T.round(2)
)


# SECTION 11: Advanced customer segmentation

def segment_analysis(data, columns):

    summary = data.groupby(columns, dropna=False).agg(

        total_sessions=("checkout_id", "count"),

        confirmed_orders=(
            "status",
            lambda x: (x == "Success").sum()
        ),

        abandoned_sessions=(
            "status",
            lambda x: (x == "Abandoned").sum()
        ),

        failed_sessions=(
            "status",
            lambda x: (x == "Failed").sum()
        ),

        delivered_orders=(
            "order_status",
            lambda x: (x == "Delivered").sum()
        )
    )

    summary["conversion_rate"] = (
        summary["confirmed_orders"]
        / summary["total_sessions"] * 100
    )

    summary["abandonment_rate"] = (
        summary["abandoned_sessions"]
        / summary["total_sessions"] * 100
    )

    summary["checkout_failure_rate"] = (
        summary["failed_sessions"]
        / summary["total_sessions"] * 100
    )

    summary["checkout_to_delivery_rate"] = (
        summary["delivered_orders"]
        / summary["total_sessions"] * 100
    )

    unsuccessful = data[
        data["status"] != "Success"
    ]

    risk = unsuccessful.groupby(
        columns, dropna=False
    )["cart_value"].sum()

    summary["cart_value_at_risk"] = (
        risk.reindex(summary.index).fillna(0)
    )

    return summary.sort_values(
        "cart_value_at_risk",
        ascending=False
    ).round(2)


# SECTION 12: Generate segmentation reports

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

print("\nDEVICE SEGMENTATION")
print("-" * 50)

device_report = segment_analysis(df, ["device"])
print(device_report)


print("\nCUSTOMER TYPE SEGMENTATION")
print("-" * 50)

customer_report = segment_analysis(
    df, ["customer_type"]
)
print(customer_report)


print("\nORDER VALUE SEGMENTATION")
print("-" * 50)

value_report = segment_analysis(
    df, ["order_value_band"]
)
print(value_report)


print("\nDEVICE X PAYMENT METHOD SEGMENTATION")
print("-" * 50)

combined_report = segment_analysis(
    df, ["device", "payment_method"]
)
print(combined_report)


print("\nSegmentation completed successfully!")
