# Amazon Sales Analysis — Project Summary

## Project Overview
Real Amazon India sales data (1.28 lakh+ orders) ka Python, SQL aur data visualization use karke analysis kiya.

**Dataset:** Amazon Sale Report.csv  
**Total Records:** 1,28,975 orders  
**Time Period:** March – June 2022  
**Domain:** Indian Fashion E-Commerce (Kurta, Sets, Western Dress, etc.)

---

## Tech Stack
| Tool | Kaise use kiya |
|------|---------------|
| Python (Pandas) | Data cleaning, manipulation, null handling |
| SQLite (SQL) | Database create kiya, GROUP BY queries se analysis |
| Matplotlib | Bar charts, histogram, pie chart |
| Seaborn | Heatmap, styled bar chart |
| CSV / File I/O | Data pipeline input/output |

---

## Project Structure
```
ECOMMERCESALESANALYSIS/
├── data/
│   ├── Amazon Sale Report.csv       ← raw data
│   ├── cleaned_data.csv             ← clean_data.py ka output
│   ├── monthly_revenue.csv          ← SQL query 1 ka output
│   ├── category_sales.csv           ← SQL query 2 ka output
│   └── top_cities.csv               ← SQL query 3 ka output
├── database/
│   └── amazon_sales.db              ← SQLite database
├── scripts/
│   ├── clean_data.py                ← Step 1: cleaning
│   ├── load_data.py                 ← Step 2: SQL analysis
│   └── visualize.py                 ← Step 3: charts
├── charts/
│   ├── 1_monthly_revenue.png
│   ├── 2_category_revenue.png
│   ├── 3_order_status.png
│   ├── 4_top_cities.png
│   ├── 5_heatmap.png
│   └── 6_amount_distribution.png
├── main.py                          ← Sab ek saath run karta hai
└── PROJECT_SUMMARY.md               ← Yeh file
```

---

## Data Cleaning Steps (clean_data.py)
1. Unwanted columns drop kiye (ASIN, promotion-ids, SKU, etc.)
2. Column names se extra spaces hataaye
3. Date column string se datetime object mein convert kiya
4. Amount aur Qty ke NaN values 0 se fill kiye
5. Duplicate Order IDs hataye — **8,597 duplicates** found
6. Cancelled orders alag rakhe — **17,185 cancelled**
7. Month aur Year columns add kiye (groupby ke liye)
8. **Final clean dataset: 1,03,193 rows**

---

## SQL Analysis (load_data.py)
SQLite database mein data load karke 5 queries chalayi:

### Query 1 — Monthly Revenue
```sql
SELECT Month, SUM(Amount) AS Total_Revenue, COUNT(*) AS Total_Orders
FROM orders WHERE Amount > 0
GROUP BY Month_Num, Month ORDER BY Month_Num
```
**Finding:** April mein sabse zyada revenue — ₹2.45 Crore

### Query 2 — Category-wise Sales
**Finding:** "Set" category top rahi — ₹3.35 Crore revenue  
"Kurta" second — ₹1.79 Crore

### Query 3 — Top Cities
**Finding:** Bengaluru #1 — 9,013 orders  
Hyderabad #2 — 6,225 orders

### Query 4 — Fulfilment Analysis
**Finding:** Amazon-fulfilled orders 71% — better avg amount

### Query 5 — Size Demand
**Finding:** M, L, XL sabse popular sizes

---

## Charts Generated (visualize.py)
| Chart | Library | Insight |
|-------|---------|---------|
| Monthly Revenue Bar | Matplotlib | April peak month |
| Category Revenue Horizontal Bar | Matplotlib | Set > Kurta > Western |
| Order Status Pie | Matplotlib | 83% orders shipped |
| Top 10 Cities Bar | Seaborn | Metro cities dominate |
| Category × Month Heatmap | Seaborn | Set consistent across months |
| Amount Distribution Histogram | Matplotlib | Most orders ₹400–₹800 |

---

## Key Business Insights
1. **Peak Month:** April 2022 — highest revenue (₹2.45 Crore, 38K orders)
2. **Top Product:** "Set" category — 38% of all revenue
3. **Top City:** Bengaluru leads with 9,013 orders
4. **Order Success Rate:** ~83% orders successfully shipped/delivered
5. **Sweet Spot Price:** Most orders fall in ₹400–₹800 range (median ₹605)
6. **Size Demand:** M, L, XL most popular — useful for inventory planning

---

## How to Run
```bash
# Option 1: Sab ek saath
python main.py

# Option 2: Step by step
python scripts/clean_data.py
python scripts/load_data.py
python scripts/visualize.py
```

**Requirements:**
```
pandas
matplotlib
seaborn
sqlite3  (Python built-in hai)
```

---

## Resume mein kaise likhein
> "Analyzed 1.28 lakh+ Amazon India sales transactions using Python (Pandas) and SQL (SQLite).  
> Performed data cleaning (removed 8,597 duplicates, handled nulls), ran GROUP BY SQL queries for  
> monthly revenue and category trends, and generated 6 analytical charts using Matplotlib and Seaborn.  
> Key finding: April was the peak revenue month at ₹2.45 Crore, with 'Set' category contributing 38% of total sales."

---

*Project by: Sandesh Chandravanshi | Data Analyst | LNCT University, Bhopal*