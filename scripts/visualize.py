# ============================================================
# visualize.py
# Kaam: Analysis results se charts banata hai aur save karta hai
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

# ---- Chart style set karo ----
# seaborn style se charts sundar lagte hain
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams["figure.dpi"] = 120
plt.rcParams["font.size"] = 11

CHARTS_DIR = "charts"
DATA_DIR   = "data"

# ---- Data load karo (load_data.py ke output files) ----
print(">>> Data files load ho rahi hain...")
monthly  = pd.read_csv(os.path.join(DATA_DIR, "monthly_revenue.csv"))
category = pd.read_csv(os.path.join(DATA_DIR, "category_sales.csv"))
cities   = pd.read_csv(os.path.join(DATA_DIR, "top_cities.csv"))
cleaned  = pd.read_csv(os.path.join(DATA_DIR, "cleaned_data.csv"))
print("    Load complete!")


# ================================================================
# CHART 1: Monthly Revenue Bar Chart
# ================================================================
# Har month ka total revenue dikhata hai
# Kaun sa month best raha — yeh isse pata chalta hai

print("\n>>> Chart 1: Monthly Revenue bana raha hai...")

fig, ax = plt.subplots(figsize=(10, 5))

bars = ax.bar(
    monthly["Month"],          # X-axis: month names
    monthly["Total_Revenue"],  # Y-axis: revenue amount
    color=sns.color_palette("Blues_d", len(monthly)),
    edgecolor="white"
)

# Har bar ke upar value dikhao (lakh mein)
for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,  # center mein
        height + 20000,                      # thoda upar
        f"₹{height/100000:.1f}L",           # format: ₹2.3L
        ha="center", va="bottom", fontsize=9, fontweight="bold"
    )

# Y-axis ko lakh mein format karo
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/100000:.0f}L"))

ax.set_title("Monthly Revenue — Amazon India Sales (2022)", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (in Lakhs ₹)")
plt.xticks(rotation=15)
plt.tight_layout()

save_path = os.path.join(CHARTS_DIR, "1_monthly_revenue.png")
plt.savefig(save_path)
plt.close()
print(f"    Saved: {save_path}")


# ================================================================
# CHART 2: Category-wise Revenue — Horizontal Bar
# ================================================================
# Kaunsi category ne sabse zyada revenue diya

print("\n>>> Chart 2: Category Revenue bana raha hai...")

fig, ax = plt.subplots(figsize=(10, 6))

# Sort by revenue
category_sorted = category.sort_values("Revenue", ascending=True)

colors = sns.color_palette("Set2", len(category_sorted))
bars = ax.barh(
    category_sorted["Category"],
    category_sorted["Revenue"],
    color=colors,
    edgecolor="white"
)

# Har bar ke end pe value
for bar, val in zip(bars, category_sorted["Revenue"]):
    ax.text(
        val + 50000,
        bar.get_y() + bar.get_height() / 2,
        f"₹{val/100000:.1f}L",
        va="center", fontsize=9
    )

ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/100000:.0f}L"))
ax.set_title("Revenue by Product Category", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Total Revenue (₹)")
ax.set_ylabel("Category")
plt.tight_layout()

save_path = os.path.join(CHARTS_DIR, "2_category_revenue.png")
plt.savefig(save_path)
plt.close()
print(f"    Saved: {save_path}")


# ================================================================
# CHART 3: Order Status Pie Chart
# ================================================================
# Shipped vs Cancelled vs Returned — kitne orders successful rahe

print("\n>>> Chart 3: Order Status bana raha hai...")

status_counts = cleaned["Status"].value_counts()

# Status ko simple groups mein compress karo
def simplify_status(s):
    if "Shipped" in s:
        return "Shipped / Delivered"
    elif "Cancelled" in s:
        return "Cancelled"
    elif "Pending" in s:
        return "Pending"
    else:
        return "Other"

simplified = cleaned["Status"].apply(simplify_status).value_counts()

fig, ax = plt.subplots(figsize=(7, 7))
wedges, texts, autotexts = ax.pie(
    simplified,
    labels=simplified.index,
    autopct="%1.1f%%",
    startangle=140,
    colors=sns.color_palette("pastel"),
    wedgeprops={"edgecolor": "white", "linewidth": 1.5}
)

for t in autotexts:
    t.set_fontsize(10)
    t.set_fontweight("bold")

ax.set_title("Order Status Distribution", fontsize=14, fontweight="bold", pad=15)
plt.tight_layout()

save_path = os.path.join(CHARTS_DIR, "3_order_status.png")
plt.savefig(save_path)
plt.close()
print(f"    Saved: {save_path}")


# ================================================================
# CHART 4: Top 10 Cities — Seaborn Bar
# ================================================================
# Kahan se sabse zyada orders aaye

print("\n>>> Chart 4: Top Cities bana raha hai...")

fig, ax = plt.subplots(figsize=(11, 5))

top10 = cities.head(10)
sns.barplot(
    data=top10,
    x="City",
    y="Orders",
    hue="City",
    palette="rocket_r",
    legend=False,
    ax=ax
)

ax.set_title("Top 10 Cities by Number of Orders", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("City")
ax.set_ylabel("Number of Orders")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()

save_path = os.path.join(CHARTS_DIR, "4_top_cities.png")
plt.savefig(save_path)
plt.close()
print(f"    Saved: {save_path}")


# ================================================================
# CHART 5: Heatmap — Monthly + Category Revenue
# ================================================================
# Kaun sa category kaun se month mein best perform kiya

print("\n>>> Chart 5: Heatmap bana raha hai...")

# Pivot table: rows = Category, columns = Month
pivot = cleaned[cleaned["Amount"] > 0].pivot_table(
    values="Amount",
    index="Category",
    columns="Month",
    aggfunc="sum",
    fill_value=0
)

# Month order fix karo
month_order = ["April", "May", "June"]
pivot = pivot[[m for m in month_order if m in pivot.columns]]

fig, ax = plt.subplots(figsize=(10, 6))
sns.heatmap(
    pivot / 100000,     # values lakh mein
    annot=True,
    fmt=".1f",
    cmap="YlOrRd",
    linewidths=0.5,
    ax=ax,
    cbar_kws={"label": "Revenue (₹ Lakhs)"}
)

ax.set_title("Category × Month Revenue Heatmap (₹ Lakhs)", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Month")
ax.set_ylabel("Category")
plt.tight_layout()

save_path = os.path.join(CHARTS_DIR, "5_heatmap.png")
plt.savefig(save_path)
plt.close()
print(f"    Saved: {save_path}")


# ================================================================
# CHART 6: Amount Distribution — Histogram
# ================================================================
# Orders ki price distribution — zyada orders kis price range mein

print("\n>>> Chart 6: Amount Distribution bana raha hai...")

amount_data = cleaned[(cleaned["Amount"] > 0) & (cleaned["Amount"] < 3000)]["Amount"]

fig, ax = plt.subplots(figsize=(10, 5))
ax.hist(amount_data, bins=50, color="#4C72B0", edgecolor="white", alpha=0.85)
ax.axvline(amount_data.mean(), color="red", linestyle="--", linewidth=1.5, label=f"Mean: ₹{amount_data.mean():.0f}")
ax.axvline(amount_data.median(), color="green", linestyle="--", linewidth=1.5, label=f"Median: ₹{amount_data.median():.0f}")

ax.set_title("Order Amount Distribution", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Order Amount (₹)")
ax.set_ylabel("Number of Orders")
ax.legend()
plt.tight_layout()

save_path = os.path.join(CHARTS_DIR, "6_amount_distribution.png")
plt.savefig(save_path)
plt.close()
print(f"    Saved: {save_path}")


print("\n✅ Saare charts ban gaye!")
print(f"   Charts folder: {CHARTS_DIR}/")
print("   Files: 1_monthly_revenue.png, 2_category_revenue.png,")
print("          3_order_status.png, 4_top_cities.png,")
print("          5_heatmap.png, 6_amount_distribution.png")