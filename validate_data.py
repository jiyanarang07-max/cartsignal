
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("checkouts_cleaned.csv")

print("CARTSIGNAL BUSINESS LOGIC VALIDATION")
print("Total records:", len(df))

# Identify checkout categories
successful = df["status"] == "Success"
abandoned = df["status"] == "Abandoned"
failed = df["status"] == "Failed"
cod = df["payment_method"] == "COD"

# Define validation rules
checks = {

    "Duplicate checkout IDs":
        df["checkout_id"].duplicated().sum(),

    "Missing checkout IDs":
        df["checkout_id"].isna().sum(),

    "Invalid checkout status":
        (~df["status"].isin(
            ["Success", "Abandoned", "Failed"]
        )).sum(),

    "Successful checkouts without order ID":
        (successful & df["order_id"].isna()).sum(),

    "Unsuccessful checkouts with order ID":
        (~successful & df["order_id"].notna()).sum(),

    "COD sessions with online payment attempts":
        (cod & (df["payment_attempted"] == "Yes")).sum(),

    "Abandoned sessions with payment attempts":
        (abandoned & (
            df["payment_attempted"] != "No"
        )).sum(),

    "Abandoned sessions with COD confirmation":
        (abandoned & (
            df["cod_confirmation_attempted"] != "No"
        )).sum(),

    "Successful orders with invalid fulfilment status":
        (successful & ~df["order_status"].isin(
            ["Delivered", "Cancelled", "RTO"]
        )).sum(),

    "Unsuccessful checkouts with fulfilment status":
        (~successful & (
            df["order_status"] != "Not applicable"
        )).sum(),

    "Failed checkouts without failure reason":
        (failed & df["failure_reason"].isna()).sum(),

    "Online checkout without payment attempt":
        (~cod & ~abandoned & (
            df["payment_attempted"] != "Yes"
        )).sum(),

    "COD checkout without confirmation attempt":
        (cod & ~abandoned & (
            df["cod_confirmation_attempted"] != "Yes"
        )).sum()
}

# Display validation results
for rule, violations in checks.items():

    result = "PASS" if violations == 0 else "FAIL"

    print(f"{result} | {rule}: {violations}")

# Final result
if all(value == 0 for value in checks.values()):

    print("\nAll business validation checks passed!")

else:

    raise ValueError(
        "Business logic violations detected."
    )
