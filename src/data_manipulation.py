import pandas as pd

def build_analysis_tables(data):
    by_product = data.groupby(["Product", "Category"], as_index=False).agg(
        Orders=("Order_ID", "nunique"), Units=("Quantity", "sum"), Revenue=("Revenue", "sum"))
    by_region = data.groupby("Region", as_index=False).agg(
        Orders=("Order_ID", "nunique"), Revenue=("Revenue", "sum"))
    monthly = data.assign(Month=data["Order_Date"].dt.to_period("M").astype(str)).groupby(
        "Month", as_index=False)["Revenue"].sum()
    return by_product, by_region, monthly
