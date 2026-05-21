# ============================================================
# clean_data.py
# Kaam: Raw CSV ko saaf karke cleaned CSV save karta hai
# ============================================================

import pandas as pd
import os

# ---- Step 1: Data Load karo ----
RAW_PATH = os.path.join("data", "Amazon Sale Report.csv")
CLEAN_PATH = os.path.join("data", "cleaned_data.csv")

print(">>> Data load ho raha hai...")
df = pd.read_csv(RAW_PATH, sep='\t', low_memory=False)
print(f"    Rows: {len(df)}, Columns: {len(df.columns)}")


# ---- Step 2: Unwanted columns hatao ----
columns_to_drop = [
    "index", "ASIN", "promotion-ids", "Unnamed: 22",
    "SKU", "Style", "ship-postal-code", "ship-country", "currency"
]
columns_to_drop = [c for c in columns_to_drop if c in df.columns]
df.drop(columns=columns_to_drop, inplace=True)
print(f">>> Columns drop kiye: {len(columns_to_drop)}")


# ---- Step 3: Column names clean karo ----
df.columns = df.columns.str.strip()
print(">>> Column names clean kiye (extra spaces hataaye)")


# ---- Step 4: Date column fix karo ----
# Pehle %m-%d-%y try karo, phir %d-%m-%y, phir mixed
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")

# Jo dates parse nahi hue, unhe doosre format se try karo
mask = df["Date"].isna()
df.loc[mask, "Date"] = pd.to_datetime(
    df.loc[mask, "Date"].astype(str).str.strip(),
    dayfirst=True, errors="coerce"
)

print(f">>> Date column convert kiya. Invalid dates: {df['Date'].isna().sum()}")

# Invalid date wali rows hatao
df = df.dropna(subset=["Date"])
print(f">>> Invalid date wali rows hatai. Remaining rows: {len(df)}")


# ---- Step 5: Amount column clean karo ----
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)
print(f">>> Amount ke NaN values 0 se fill kiye")


# ---- Step 6: Qty column clean karo ----
df["Qty"] = pd.to_numeric(df["Qty"], errors="coerce").fillna(0).astype(int)
print(f">>> Qty column clean kiya")


# ---- Step 7: Duplicate rows hatao ----
before = len(df)
df.drop_duplicates(subset=["Order ID"], inplace=True)
after = len(df)
print(f">>> Duplicates hataaye: {before - after} rows remove hue")


# ---- Step 8: Sirf valid orders rakho ----
df_cancelled = df[df["Status"] == "Cancelled"].copy()
df_active = df[df["Status"] != "Cancelled"].copy()
print(f">>> Active orders: {len(df_active)} | Cancelled orders: {len(df_cancelled)}")


# ---- Step 9: Month aur Year nikaalo ----
df_active["Month"] = df_active["Date"].dt.month_name()
df_active["Month_Num"] = df_active["Date"].dt.month
df_active["Year"] = df_active["Date"].dt.year
print(">>> Month aur Year columns add kiye")


# ---- Step 10: Save karo ----
df_active.to_csv(CLEAN_PATH, index=False)
print(f"\n✅ Cleaned data save hua: {CLEAN_PATH}")
print(f"   Final rows: {len(df_active)}, Columns: {len(df_active.columns)}")
print(f"\nColumn list:\n{list(df_active.columns)}")