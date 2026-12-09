
import pandas as pd
import sqlite3
import math

df = pd.read_csv("checkouts_cleaned.csv")

# Independently calculate metrics using Python

total = len(df)

confirmed = 0
risk = 0
online_attempts = 0
online_failures = 0

for row in df.itertuples(index=False):

    if row.status == "Success":
        confirmed += 1

    if row.status in ["Abandoned", "Failed"]:
        risk += row.cart_value

    if (
        row.payment_method in ["UPI", "Card"]
        and row.payment_attempted == "Yes"
    ):
        online_attempts += 1

        if row.status == "Failed":
            online_failures += 1

# Retrieve corresponding SQL metrics

conn = sqlite3.connect("cartsignal.db")

sql_total, sql_confirmed, sql_risk = conn.execute("""
    SELECT
        COUNT(*),
        SUM(CASE WHEN status = 'Success'
            THEN 1 ELSE 0 END),
        SUM(CASE WHEN status IN ('Abandoned', 'Failed')
            THEN cart_value ELSE 0 END)
    FROM checkouts
""").fetchone()

sql_attempts, sql_failures = conn.execute("""
    SELECT
        COUNT(*),
        SUM(CASE WHEN status = 'Failed'
            THEN 1 ELSE 0 END)
    FROM checkouts
    WHERE payment_method IN ('UPI', 'Card')
        AND payment_attempted = 'Yes'
""").fetchone()

conn.close()

# Compare Python and SQL results

checks = {
    "Total sessions": total == sql_total,
    "Confirmed orders": confirmed == sql_confirmed,
    "Cart value at risk": math.isclose(
        risk, sql_risk, rel_tol=0, abs_tol=0.01
    ),
    "Online attempts": online_attempts == sql_attempts,
    "Online failures": online_failures == sql_failures
}

print("CARTSIGNAL METRIC VERIFICATION")
print("=" * 45)

for metric, passed in checks.items():
    result = "PASS" if passed else "FAIL"
    print(f"{result} | {metric}")

assert all(checks.values()), "Metric mismatch detected"

print("\nAll metric verification checks passed!")
