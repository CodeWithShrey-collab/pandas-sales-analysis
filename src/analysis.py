import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

RAW_FILE = DATA_DIR / "raw_sales.csv"
CLEANED_FILE = DATA_DIR / "cleaned_sales.csv"

OUTPUT_DIR.mkdir(exist_ok=True)

df=pd.read_csv(RAW_FILE)

print("Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nDatatypes:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

#Removing duplicate rows
df=df.drop_duplicates()

#Fixing date format
df["order_date"]=pd.to_datetime(df["order_date"],errors="coerce",dayfirst=True)

#Handling missing text values
df["customer_name"]=df["customer_name"].fillna("Unkown Customer")
df["city"]=df["city"].fillna("Unkown City")
df["category"]=df["category"].fillna("Unkown Category")

#Handling missing discount
df["discount"]=df["discount"].fillna(0)

#Fixing numeric columns
df["quantity"]=pd.to_numeric(df["quantity"],errors="coerce")
df["unit_price"]=pd.to_numeric(df["unit_price"],errors="coerce")
df["discount"]=pd.to_numeric(df["discount"],errors="coerce")

#Fixing missing and wrong quantity
df["quantity"]=df["quantity"].fillna(0)
df.loc[df["quantity"]<=0,"quantity"]=1

#Fixing wrong unit price
df["unit_price"]=df["unit_price"].abs()
df["unit_price"]=df["unit_price"].fillna(df["unit_price"].median())

#Fixing discount range
df["discount"]=df["discount"].clip(lower=0,upper=1)

#Removing invalid date rows
df=df.dropna(subset=["order_date"])

#Creating new useful columns
df["month"] = df["order_date"].dt.to_period("M").astype(str)
df["gross_sales"] = df["quantity"] * df["unit_price"]
df["discount_amount"] = df["gross_sales"] * df["discount"]
df["net_sales"] = df["gross_sales"] - df["discount_amount"]

df["month"] = df["order_date"].dt.to_period("M").astype(str)
df["year"] = df["order_date"].dt.year
df["day_name"] = df["order_date"].dt.day_name()

#Monthly revenue summary
monthly_revenue=(df.groupby("month",as_index=False)["net_sales"].sum().rename(columns={"net_sales":"monthly_revenue"}).sort_values("month"))

#Category Summary
category_summary = (
    df.groupby("category", as_index=False)
    .agg(
        total_orders=("order_id", "count"),
        total_quantity=("quantity", "sum"),
        total_revenue=("net_sales", "sum"),
        average_order_value=("net_sales", "mean")
    )
    .sort_values("total_revenue", ascending=False)
)

#City Summary
city_summary = (
    df.groupby("city", as_index=False)
    .agg(
        total_orders=("order_id", "count"),
        total_revenue=("net_sales", "sum")
    )
    .sort_values("total_revenue", ascending=False)
)

#Top Customers
top_customers = (
    df.groupby("customer_name", as_index=False)
    .agg(
        total_orders=("order_id", "count"),
        total_spent=("net_sales", "sum")
    )
    .sort_values("total_spent", ascending=False)
    .head(10)
)

df.to_csv(CLEANED_FILE, index=False)

monthly_revenue.to_csv(OUTPUT_DIR / "monthly_revenue.csv", index=False)

category_summary.to_csv(OUTPUT_DIR / "category_summary.csv", index=False)

city_summary.to_csv(OUTPUT_DIR / "city_summary.csv", index=False)

top_customers.to_csv(OUTPUT_DIR / "top_customers.csv", index=False)

print("Cleaning completed successfully!")
print("Cleaned data saved to:", CLEANED_FILE)
print("Summary files saved inside:", OUTPUT_DIR)
