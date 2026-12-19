import pandas as pd
import matplotlib.pyplot as plt

store = pd.read_csv("Supercleaned_store.csv")

# Calculate KPIs
total_sales = store["Sales"].sum()
total_profit = store["Profit"].sum()
total_orders = store["Order ID"].nunique()
total_customers = store["Customer ID"].nunique()

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(12, 7))

fig.suptitle("SUPERSTORE BUSINESS OVERVIEW",
             fontsize=18, fontweight="bold")

# KPI 1 - Total Sales
axes[0, 0].text(0.5, 0.6, f"${total_sales:,.2f}",
                ha="center", va="center", fontsize=22,
                fontweight="bold")
axes[0, 0].set_title("TOTAL SALES")

# KPI 2 - Total Profit
axes[0, 1].text(0.5, 0.6, f"${total_profit:,.2f}",
                ha="center", va="center", fontsize=22,
                fontweight="bold")
axes[0, 1].set_title("TOTAL PROFIT")

# KPI 3 - Total Orders
axes[1, 0].text(0.5, 0.6, f"{total_orders:,}",
                ha="center", va="center", fontsize=22,
                fontweight="bold")
axes[1, 0].set_title("TOTAL ORDERS")

# KPI 4 - Total Customers
axes[1, 1].text(0.5, 0.6, f"{total_customers:,}",
                ha="center", va="center", fontsize=22,
                fontweight="bold")
axes[1, 1].set_title("TOTAL CUSTOMERS")

# Format KPI cards
for ax in axes.flat:
    ax.set_facecolor("#EAF2F8")
    ax.set_xticks([])
    ax.set_yticks([])

    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_linewidth(1.5)

plt.tight_layout(rect=[0, 0, 1, 0.93])
plt.show()