import pandas as pd
store = pd.read_csv("Superstore.csv")
cleaned_store=store.copy()
print(cleaned_store.shape)
print(cleaned_store.columns)
print(cleaned_store.dtypes)
print(cleaned_store.head(10))
print(cleaned_store.tail(10))
numeric_coloum = ["Sales", "Profit", "Quantity", "Discount"]
for col in numeric_coloum:
    print("Mean:",cleaned_store[col].mean())
    print("Median:",cleaned_store[col].median())
    print("Standard Daviation:",cleaned_store[col].std())
    print("Minium:",cleaned_store[col].min())
    print("Maximum:",cleaned_store[col].max())
    print("Describe:",cleaned_store[col].describe())
category_analysis = ["Region", "Category", "Sub-Category", "Segment", "Ship Mode"]
for col in category_analysis:
    print(cleaned_store[col].value_counts())
total_sales = cleaned_store["Sales"].sum()
print(total_sales)
total_profit = cleaned_store["Profit"].sum()
print(total_profit)
total_quantity = cleaned_store["Quantity"].sum()
print(total_quantity)
average_sales = cleaned_store.groupby("Order ID")["Sales"].sum().mean()
print(round(average_sales,2))
unique_orders = cleaned_store["Order ID"].nunique()
print(unique_orders)
unique_customers = cleaned_store["Customer Name"].nunique()
print(unique_customers)
#region with the most orders
most_orders_region = cleaned_store.groupby("Region")["Order ID"].nunique()
top_customer_region = most_orders_region.sort_values(ascending=False)
print("Region with most orders:","\n", top_customer_region.head(1))
#Category with highest sales.
highest_sales_category = cleaned_store.groupby("Category")["Sales"].sum()
top_sales_category = highest_sales_category.sort_values(ascending=False)
print("Category with highest Sales:","\n",top_sales_category.head(1))
#Category with the highest profit.
highest_profit_category = cleaned_store.groupby("Category")["Profit"].sum()
top_profit_category =highest_profit_category.sort_values(ascending=False)
print("Category with highest Profit:","\n",top_profit_category.head(1))
#Segment with most customers.
most_segment_customers = cleaned_store.groupby("Segment")["Customer Name"].nunique()
top_cutomer = most_segment_customers.sort_values(ascending=False)
print("Top Customer in segment:","\n",top_cutomer.head(1))
#Average Discount
average_discount = cleaned_store["Discount"].mean()
print("Average Discount:",average_discount)
