import pandas as pd
import matplotlib.pyplot as plt
store = pd.read_csv("Supercleaned_store.csv")
print(store.columns)
#Converting dates into date formate.
store["Order Date"]=pd.to_datetime(store["Order Date"])
store["Ship Date"]=pd.to_datetime(store["Ship Date"])
#Making a new colum for months.
store["Month"]=store["Order Date"].dt.to_period("M").astype(str)
#Finding monthly sales.
monthly_sales = store.groupby("Month")["Sales"].sum().reset_index()
#Ploting a chat that shows Monthly Sales Trend.
plt.figure(figsize=(12,6))
plt.plot(
    monthly_sales["Month"],
    monthly_sales["Sales"],
    marker ="o"
)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation =45)
plt.grid(True)
plt.tight_layout()
plt.show()
#Finding monthly profit.
monthly_sales = store.groupby("Month")["Profit"].sum().reset_index()
#Ploting a chat that shows Monthly Profit Trend.
plt.figure(figsize=(12,6))
plt.plot(
    monthly_sales["Month"],
    monthly_sales["Profit"],
    marker ="o"
)
plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Profit")
plt.xticks(rotation =45)
plt.grid(True)
plt.tight_layout()
plt.show()
#Calculating Sales by Region,
total_sales_region = store.groupby("Region")["Sales"].sum().reset_index()
sales_region = total_sales_region.sort_values(by="Sales",ascending=False)
#Highest performing sales by region.
highest_regiion = sales_region.iloc[0]
#Ploting a chart for Sales by Region.
plt.figure(figsize=(10,6))
bars =plt.bar(
    sales_region["Region"],
    sales_region["Sales"]
)
bars[0].set_color("orange")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
for bar in bars:
    height=bar.get_height()
    plt.text(
        bar.get_x()+bar.get_width()/2,
        height,
        f"{height:,.0f}",
        ha="center",
        va="bottom"
    )
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()
#Calculating Sales by Category.
total_sales_category = store.groupby("Category")["Sales"].sum().reset_index()
#Ploting a chart for Sales by Category.
plt.figure(figsize=(10,6))
plt.bar(
    total_sales_category["Category"],
    total_sales_category["Sales"]
)
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()
#Calculating Sales by Sub-Category.
total_sales_sub_category = store.groupby("Sub-Category")["Sales"].sum().reset_index()
sales_sub_category = total_sales_sub_category.sort_values(by="Sales",ascending=False)
#Finding Top 10 sub category by sales.
top_10 = sales_sub_category.head(10)
#Ploting a chart for top 10 Sub Category by sales.
plt.figure(figsize=(10,6))
plt.barh(
    top_10["Sub-Category"],
    top_10["Sales"]
)
plt.title("Top 10 Sub-Category by Sales")
plt.xlabel("Sales")
plt.ylabel("Sub-Category")
plt.tight_layout()
plt.show()
#Calculating Profit by Region,
total_profit_region = store.groupby("Region")["Profit"].sum().reset_index()
profit_region = total_profit_region.sort_values(by="Profit",ascending=False)
#Highest performing profit by region.
highest_profit_region = profit_region.iloc[0]
#Ploting a chart for Profit by Region.
plt.figure(figsize=(10,6))
bars =plt.bar(
    profit_region["Region"],
    profit_region["Profit"]
)
bars[0].set_color("orange")
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
for bar in bars:
    height=bar.get_height()
    plt.text(
        bar.get_x()+bar.get_width()/2,
        height,
        f"{height:,.0f}",
        ha="center",
        va="bottom"
    )
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()
#Calculating Profit by Category.
total_profit_category_unsorted = store.groupby("Category")["Profit"].sum().reset_index()
total_profit_category = total_profit_category_unsorted.sort_values(by="Profit", ascending=False)
highest_category = total_profit_category.iloc[0]
#Ploting a chart for Profit by Category.
plt.figure(figsize=(10,6))
plt.bar(
    total_profit_category["Category"],
    total_profit_category["Profit"],
    color =["Orange","skyblue","skyblue"]
)
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()
#Calculation Profit by Segmnet.
total_profit_segment = store.groupby("Segment")["Profit"].sum().reset_index()
sorted_segment = total_profit_segment.sort_values(by="Profit",ascending=False)
highest_segment = sorted_segment.iloc[0]
#Ploting chart for Segment with highest Profit.
plt.figure(figsize=(10,6))
bars = plt.bar(
    sorted_segment["Segment"],
    sorted_segment["Profit"],
    color=["orange","skyblue","skyblue"]
)
plt.title("Profit by Segment")
plt.xlabel("Segment")
plt.ylabel("Profit")
for bar in bars:
    height=bar.get_height()
    plt.text(
        bar.get_x()+bar.get_width()/2,
        height+1500,
        f"{height:,.0f}",
        ha="center",
        va="bottom"
    )
plt.ylim(0,sorted_segment["Profit"].max()*1.15)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()
#Plotting Sales vs Profit chart.
plt.figure(figsize=(10,6))
for category in store["Category"].unique():
    category_data = store[store["Category"]==category]
    plt.scatter(
        category_data["Sales"],
        category_data["Profit"],
        label=category
    )
plt.axhline(
    y=0,
    color = "Red",
    linestyle = "--",
    linewidth=1.5,
    label = "Zero Profit"
)
plt.title("Sales vs Profit by Category")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.legend(title="Category")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
#Ploting the Discount vs Profit chart.
plt.figure(figsize=(10,6))
for category in store["Category"].unique():
    category_datas = store[store["Category"]==category]
    plt.scatter(
        category_datas["Discount"],
        category_datas["Profit"],
        label = category,
        alpha=0.6
    )
plt.axhline(
    y=0,
    color="red",
    linestyle="--",
    linewidth=1.5,
    label="Zero Profit"
)
plt.title("Discount vs Profit Relationship")
plt.xlabel("Discount")
plt.ylabel("Profit")
plt.legend(title="Category")
plt.grid(alpha=0.6)
plt.tight_layout()
plt.show()
order_summery = store.groupby("Ship Mode")["Order ID"].nunique().reset_index()
print(order_summery)
sorted_order_summery = order_summery.sort_values(by="Order ID",ascending=False)
highest_ship_mode = sorted_order_summery.iloc[0]
print(highest_ship_mode)
plt.figure(figsize=(10,6))
bars = plt.bar(
    sorted_order_summery["Ship Mode"],
    sorted_order_summery["Order ID"],
    color = ["Orange"]+["skyblue"]*(len(sorted_order_summery)-1)
)
for bar in bars:
    height=bar.get_height()
    plt.text(
        bar.get_x()+bar.get_width()/2,
        height +100,
        f"{height:,.0f}",
        ha="center",
        va="bottom"
    )
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.ylim(0, sorted_order_summery["Order ID"].max()*1.15)
plt.title("Order Distribution by Ship Mode")
plt.xlabel("Ship Mode")
plt.ylabel("Order ID")
plt.tight_layout()
plt.show()
plt.figure(figsize=(10,6))
bars = plt.hist(
    store["Quantity"],
    bins=10,
    edgecolor="black"
)
plt.title("Quantity Distribution")
plt.xlabel("Quantity")
plt.ylabel("Frequency")
plt.grid(axis="y", linestyle="--",alpha=0.4)
plt.tight_layout()
plt.show()
plt.figure(figsize=(10,6))
plt.hist(
    store["Sales"],
    bins=20,
    edgecolor="Black"
)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.grid(axis="y",linestyle="--",alpha=0.4)
plt.tight_layout()
plt.show()
plt.figure(figsize=(10,6))
plt.hist(
    store["Profit"],
    bins=30,
    edgecolor="Black"
)
plt.axvline(
    x=0,
    linestyle="--",
    color="red",
    linewidth=2,
    label="Zero Profit"
)
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.legend()
plt.grid(axis="y",linestyle="--",alpha=0.4)
plt.tight_layout()
plt.show()