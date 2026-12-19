import pandas as pd
store = pd.read_csv("Superstore.csv")
missing_values = store.isna().sum()
print(missing_values)
print(missing_values[missing_values.values>0])
missing_percentage = (missing_values/len(store)*100)
print(missing_percentage)
"""There is no missing values."""
duplicate_rows = store.duplicated().sum()
print(duplicate_rows)
cleaned_store = store.drop_duplicates()
print(store.shape[0])
print(cleaned_store.shape[0])
missing_value = cleaned_store.isna().sum()
print(missing_value)
duplicate_row= cleaned_store.duplicated().sum()
print(duplicate_row)
"""There is no duplicate rows."""
cleaned_store["Order Date"] = pd.to_datetime(cleaned_store["Order Date"], dayfirst=True)
cleaned_store["Ship Date"] = pd.to_datetime(cleaned_store["Ship Date"], dayfirst=True)
print(cleaned_store["Order Date"].dtype)
print(cleaned_store["Ship Date"].dtype)
print(cleaned_store["Sales"].dtype)
print(cleaned_store["Profit"].dtype)
print(cleaned_store["Quantity"].dtype)
text_column = cleaned_store.select_dtypes(include=["object"]).columns
for col in text_column:
    count = (cleaned_store[col] !=cleaned_store[col].str.strip()).sum()
    print(f"{col}:{count}")
check_column = ["Category", "Region", "Segment"]
for col in check_column:
    print(cleaned_store[col].unique())
numeric_columns=["Sales", "Profit","Quantity"]
for col in numeric_columns:
    negative_count = (cleaned_store[col]<0).sum()
    print(negative_count)
    if negative_count>0:
        print(cleaned_store.loc[cleaned_store[col]<0,[col]])
negative_records = cleaned_store.loc[
    (cleaned_store["Sales"]<0)|
    (cleaned_store["Profit"]<0)|
    (cleaned_store["Quantity"]<0)
]
print(negative_records)
cleaned_store.to_csv("Supercleaned_store.csv",index=False)