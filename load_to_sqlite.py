from sqlalchemy import create_engine
import pandas as pd

engine = create_engine("sqlite:///bluestock_mf.db")

# Fund Master
pd.read_csv("data/raw/01_fund_master.csv").to_sql(
    "dim_fund",
    engine,
    if_exists="replace",
    index=False
)

# NAV History
pd.read_csv("data/processed/nav_history_clean.csv").to_sql(
    "fact_nav",
    engine,
    if_exists="replace",
    index=False
)

# Transactions
pd.read_csv("data/processed/investor_transactions_clean.csv").to_sql(
    "fact_transactions",
    engine,
    if_exists="replace",
    index=False
)

# Performance
pd.read_csv("data/processed/scheme_performance_clean.csv").to_sql(
    "fact_performance",
    engine,
    if_exists="replace",
    index=False
)

print("Database Loaded Successfully!")