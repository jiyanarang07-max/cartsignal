
import sqlite3
import pandas as pd
from pathlib import Path

# Locate project files
base_dir = Path(__file__).resolve().parent

database_path = base_dir / "cartsignal.db"

sql_path = base_dir / "sql" / "business_queries.sql"

# Read SQL queries
sql_text = sql_path.read_text(encoding="utf-8")

queries = sql_text.split(";")

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

print("CARTSIGNAL SQL BUSINESS ANALYSIS")
print("=" * 50)

# Connect to database in read-only mode
conn = sqlite3.connect(
    database_path.as_uri() + "?mode=ro",
    uri=True
)

try:
    query_number = 1

    for query in queries:

        query = query.strip()

        if not query:
            continue

        # Skip blocks containing only comments
        if not any(
            line.strip()
            and not line.strip().startswith("--")
            for line in query.splitlines()
        ):
            continue

        print(f"\nQUERY {query_number}")
        print("-" * 50)

        print(query)

        result = pd.read_sql_query(query, conn)

        print("\nRESULT:")
        print(result.to_string(index=False))

        query_number += 1

finally:
    conn.close()

print("\nSQL analysis completed successfully!")
