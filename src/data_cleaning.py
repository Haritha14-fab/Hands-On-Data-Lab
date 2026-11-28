import pandas as pd

def clean_sales_data(path):
    """Load sample sales data, remove duplicate orders and handle missing values."""
    data = pd.read_csv(path, parse_dates=["Order_Date"])
    data = data.drop_duplicates(subset=["Order_ID"]).copy()
    data["Region"] = data["Region"].fillna("Unknown")
    data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce")
    data["Unit_Price"] = pd.to_numeric(data["Unit_Price"], errors="coerce")
    data = data.dropna(subset=["Order_Date", "Quantity", "Unit_Price"])
    data["Revenue"] = data["Quantity"] * data["Unit_Price"]
    return data
