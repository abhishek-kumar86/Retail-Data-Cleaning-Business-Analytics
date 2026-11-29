"""Reusable helpers for the Retail Data Cleaning & Business Analytics project."""
import numpy as np
import pandas as pd

def audit_data(data):
    """Return missing-value, unique-value, and dtype audit."""
    return pd.DataFrame({
        "Missing Values": data.isna().sum(),
        "Missing Percent": (data.isna().mean() * 100).round(2),
        "Unique Values": data.nunique(dropna=True),
        "Data Type": data.dtypes.astype(str),
    })

def clean_retail_data(data):
    """Clean and classify transactions while retaining return/cancellation evidence."""
    clean = data.copy()
    clean.columns = clean.columns.str.strip()
    clean = clean.drop_duplicates().copy()
    for col in ["InvoiceNo", "StockCode", "Description", "Country"]:
        clean[col] = clean[col].astype("string").str.strip()
    clean["Description"] = clean["Description"].fillna("Unknown Product")
    clean["CustomerID"] = clean["CustomerID"].astype("Int64")
    clean["InvoiceDate"] = pd.to_datetime(clean["InvoiceDate"], errors="coerce")
    clean["Quantity"] = pd.to_numeric(clean["Quantity"], errors="coerce")
    clean["UnitPrice"] = pd.to_numeric(clean["UnitPrice"], errors="coerce")
    clean["Customer_Status"] = np.where(clean["CustomerID"].isna(), "Unknown Customer", "Known Customer")
    is_cancel = clean["InvoiceNo"].astype("string").str.startswith("C", na=False)
    clean["Transaction_Type"] = np.select(
        [is_cancel, clean["Quantity"] < 0],
        ["Cancellation", "Return"], default="Sale"
    )
    clean["Revenue"] = clean["Quantity"] * clean["UnitPrice"]
    clean["Valid_Sales_Record"] = (
        (~is_cancel) & (clean["Quantity"] > 0) &
        (clean["UnitPrice"] > 0) & clean["InvoiceDate"].notna()
    )
    clean["Year"] = clean["InvoiceDate"].dt.year
    clean["Month"] = clean["InvoiceDate"].dt.month
    clean["Year_Month"] = clean["InvoiceDate"].dt.to_period("M").astype("string")
    clean["Day_Name"] = clean["InvoiceDate"].dt.day_name()
    clean["Hour"] = clean["InvoiceDate"].dt.hour
    return clean
