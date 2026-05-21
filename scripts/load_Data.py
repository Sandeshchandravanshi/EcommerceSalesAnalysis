# ============================================================
# load_data.py
# Kaam: Cleaned CSV ko SQLite database mein load karta hai
#       aur SQL queries se analysis karta hai
# ============================================================

import pandas as pd
import sqlite3
import os

# ---- Paths ----
CLEAN_PATH = os.path.join("data", "cleaned_data.csv")
DB_PATH    = os.path.join("database", "amazon_sales.db")


# ---- Step 1: Cleaned data padhna ----
print(">>> Cleaned data load ho raha hai...")
df = pd.read_csv(CLEAN_PATH)
print(f"    Rows: {len(df)}")


# ---- Step 2: SQLite database banana ----
# SQLite ek file-based database hai — install karne ki zaroorat nahi
# connect() se database file create ho jaati hai automatically

print(f">>> SQLite database bana raha hai: {DB_PATH}")
conn = sqlite3.connect(DB_PATH)

# Pandas dataframe ko SQL table mein daal do
# if_exists="replace" matlab: agar table pehle se hai toh overwrite karo
df.to_sql("orders", conn, if_exists="replace", index=False)
print(">>> 'orders' table create ho gayi database mein")


# ---- Helper Function: SQL query run karo ----
def run_query(title, query):
    """
    SQL query run karta hai aur result print karta hai
    title: query ka naam (print ke liye)
    query: SQL string
    """
    print(f"\n{'='*50}")
    print(f"📊 {title}")
    print('='*50)
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))
    return result


# ================================================================
# SQL ANALYSIS QUERIES
# ================================================================

# ---- Query 1: Monthly Revenue ----
# Har month ka total revenue
# SUM(Amount) = us month mein sab orders ka total
# GROUP BY Month_Num se month-wise grouping hoti hai

q1 = run_query(
    "Monthly Revenue (INR)",
    """
    SELECT 
        Month_Num,
        Month,
        ROUND(SUM(Amount), 2) AS Total_Revenue,
        COUNT(*) AS Total_Orders
    FROM orders
    WHERE Amount > 0
    GROUP BY Month_Num, Month
    ORDER BY Month_Num
    """
)


# ---- Query 2: Category-wise Sales ----
# Kaun sa category sabse zyada bikta hai

q2 = run_query(
    "Top Categories by Revenue",
    """
    SELECT 
        Category,
        COUNT(*) AS Total_Orders,
        ROUND(SUM(Amount), 2) AS Revenue,
        ROUND(AVG(Amount), 2) AS Avg_Order_Value
    FROM orders
    WHERE Amount > 0
    GROUP BY Category
    ORDER BY Revenue DESC
    """
)


# ---- Query 3: Top 10 Cities ----
# Sabse zyada orders kahan se aaye

q3 = run_query(
    "Top 10 Cities by Orders",
    """
    SELECT 
        "ship-city" AS City,
        COUNT(*) AS Orders,
        ROUND(SUM(Amount), 2) AS Revenue
    FROM orders
    WHERE Amount > 0
    GROUP BY "ship-city"
    ORDER BY Orders DESC
    LIMIT 10
    """
)


# ---- Query 4: Fulfilment Type Analysis ----
# Amazon fulfilled vs Merchant fulfilled — kaun better hai

q4 = run_query(
    "Fulfilment Type Performance",
    """
    SELECT 
        Fulfilment,
        COUNT(*) AS Orders,
        ROUND(SUM(Amount), 2) AS Revenue,
        ROUND(AVG(Amount), 2) AS Avg_Amount
    FROM orders
    WHERE Amount > 0
    GROUP BY Fulfilment
    ORDER BY Revenue DESC
    """
)


# ---- Query 5: Size-wise demand ----
# Kaunsa size sabse zyada popular hai

q5 = run_query(
    "Size-wise Order Count",
    """
    SELECT 
        Size,
        COUNT(*) AS Total_Orders,
        ROUND(SUM(Amount), 2) AS Revenue
    FROM orders
    WHERE Amount > 0 AND Size IS NOT NULL
    GROUP BY Size
    ORDER BY Total_Orders DESC
    LIMIT 10
    """
)


# ---- Step 3: Results CSV ke roop mein save karo ----
# Ye files visualize.py mein use hongi

q1.to_csv(os.path.join("data", "monthly_revenue.csv"), index=False)
q2.to_csv(os.path.join("data", "category_sales.csv"), index=False)
q3.to_csv(os.path.join("data", "top_cities.csv"), index=False)

print("\n✅ SQL Analysis complete!")
print("   Saved: monthly_revenue.csv, category_sales.csv, top_cities.csv")

# ---- Step 4: Connection close karo ----
conn.close()
print("   Database connection close kiya")