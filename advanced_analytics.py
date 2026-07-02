import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress
import os

# Create output folders
os.makedirs("data/outputs/reports", exist_ok=True)
os.makedirs("data/outputs/charts", exist_ok=True)

# Load datasets
nav = pd.read_csv("data/processed/nav_history_clean.csv")
fund = pd.read_csv("data/raw/01_fund_master.csv")
transactions = pd.read_csv("data/processed/investor_transactions_clean.csv")

print("\nNAV History Columns")
print(nav.columns.tolist())

print("\nFund Master Columns")
print(fund.columns.tolist())

print("\nTransaction Columns")
print(transactions.columns.tolist())
# ==========================================================
# Merge NAV with Fund Master
# ==========================================================

nav = nav.merge(
    fund[["amfi_code", "scheme_name"]],
    on="amfi_code",
    how="left"
)

# ==========================================================
# Convert Date
# ==========================================================

nav["date"] = pd.to_datetime(nav["date"])

# ==========================================================
# Sort Data
# ==========================================================

nav = nav.sort_values(["amfi_code", "date"])

# ==========================================================
# Daily Returns
# ==========================================================

nav["daily_return"] = (
    nav.groupby("amfi_code")["nav"]
       .pct_change()
)

returns = nav.dropna(subset=["daily_return"])

print("Daily Returns Calculated")

# ==========================================================
# Historical VaR & CVaR
# ==========================================================

report = []

for code, group in returns.groupby("amfi_code"):

    scheme = group["scheme_name"].iloc[0]

    var95 = np.percentile(group["daily_return"], 5)

    cvar95 = group.loc[
        group["daily_return"] <= var95,
        "daily_return"
    ].mean()

    report.append({
        "amfi_code": code,
        "scheme_name": scheme,
        "VaR_95": round(var95,6),
        "CVaR_95": round(cvar95,6)
    })

report = pd.DataFrame(report)

report.to_csv(
    "data/outputs/reports/var_cvar_report.csv",
    index=False
)

print(report.head())

print("\nVaR & CVaR Report Saved Successfully")

# ==========================================================
# Rolling 90-Day Sharpe Ratio
# ==========================================================

risk_free_rate = 0.065

# Five key AMFI Codes
key_funds = [
    119551,   # SBI Bluechip
    120503,   # ICICI Bluechip
    118632,   # Nippon Large Cap
    119092,   # Axis Bluechip
    120841    # Kotak Bluechip
]

plt.figure(figsize=(12,6))

for code in key_funds:

    temp = nav[nav["amfi_code"] == code].copy()

    if len(temp) == 0:
        print(f"AMFI Code {code} not found.")
        continue

    temp = temp.sort_values("date")

    temp["rolling_mean"] = (
        temp["daily_return"]
        .rolling(90)
        .mean()
    )

    temp["rolling_std"] = (
        temp["daily_return"]
        .rolling(90)
        .std()
    )

    temp["rolling_sharpe"] = (
        (temp["rolling_mean"] - risk_free_rate/252)
        /
        temp["rolling_std"]
    ) * np.sqrt(252)

    plt.plot(
        temp["date"],
        temp["rolling_sharpe"],
        label=str(code)
    )

plt.title("Rolling 90-Day Sharpe Ratio")
plt.xlabel("Date")
plt.ylabel("Sharpe Ratio")
plt.legend()

plt.tight_layout()

plt.savefig(
    "data/outputs/charts/rolling_sharpe_chart.png"
)

plt.show()

print("\nRolling Sharpe Chart Saved Successfully")
# ==========================================================
# Investor Cohort Analysis
# ==========================================================

print("\nRunning Investor Cohort Analysis...")

# Convert transaction date
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
)

# First transaction year for each investor
first_year = (
    transactions
    .groupby("investor_id")["transaction_date"]
    .min()
    .dt.year
    .rename("cohort_year")
)

transactions = transactions.merge(
    first_year,
    on="investor_id"
)

# Only SIP transactions
sip = transactions[
    transactions["transaction_type"] == "SIP"
]

# Average SIP amount
avg_sip = sip.groupby("cohort_year")["amount_inr"].mean()

# Total invested
total_invested = sip.groupby("cohort_year")["amount_inr"].sum()

# Top fund preference
top_fund = (
    sip.groupby(["cohort_year","amfi_code"])
       .size()
       .reset_index(name="count")
)

top_fund = top_fund.loc[
    top_fund.groupby("cohort_year")["count"].idxmax()
]

# Merge scheme names
top_fund = top_fund.merge(
    fund[["amfi_code","scheme_name"]],
    on="amfi_code",
    how="left"
)

cohort = pd.DataFrame({
    "Average_SIP": avg_sip,
    "Total_Invested": total_invested
}).reset_index()

cohort = cohort.merge(
    top_fund[["cohort_year","scheme_name"]],
    on="cohort_year"
)

cohort.rename(
    columns={
        "scheme_name":"Top_Fund"
    },
    inplace=True
)

cohort.to_csv(
    "data/outputs/reports/cohort_analysis.csv",
    index=False
)

print("\nInvestor Cohort Analysis Completed")
print(cohort)
# ==========================================================
# SIP Continuity Analysis
# ==========================================================

print("\nRunning SIP Continuity Analysis...")

# Filter SIP transactions
sip = transactions[
    transactions["transaction_type"] == "SIP"
].copy()

sip["transaction_date"] = pd.to_datetime(sip["transaction_date"])

sip = sip.sort_values(
    ["investor_id", "transaction_date"]
)

results = []

for investor, group in sip.groupby("investor_id"):

    if len(group) >= 6:

        gaps = group["transaction_date"].diff().dt.days.dropna()

        avg_gap = gaps.mean()

        status = (
            "At-Risk"
            if avg_gap > 35
            else "Active"
        )

        results.append({
            "investor_id": investor,
            "sip_transactions": len(group),
            "average_gap_days": round(avg_gap,2),
            "status": status
        })

sip_report = pd.DataFrame(results)

sip_report.to_csv(
    "data/outputs/reports/sip_continuity.csv",
    index=False
)

print("\nSIP Continuity Analysis Completed")

print(sip_report.head())
# ==========================================================
# Sector HHI Concentration Analysis
# ==========================================================

print("\nRunning Sector HHI Concentration Analysis...")

portfolio = pd.read_csv("data/raw/09_portfolio_holdings.csv")

# Merge with fund master to get category and scheme name
portfolio = portfolio.merge(
    fund[["amfi_code", "scheme_name", "category"]],
    on="amfi_code",
    how="left"
)

# Keep only Equity funds
portfolio = portfolio[
    portfolio["category"] == "Equity"
]

results = []

for code, group in portfolio.groupby("amfi_code"):

    scheme = group["scheme_name"].iloc[0]

    # Sector-wise total weights
    sector_weights = (
        group.groupby("sector")["weight_pct"]
        .sum()
    )

    # Convert percentage to fraction
    sector_weights = sector_weights / 100

    # HHI Calculation
    hhi = (sector_weights ** 2).sum()

    results.append({
        "amfi_code": code,
        "scheme_name": scheme,
        "HHI": round(hhi, 4)
    })

hhi_df = pd.DataFrame(results)

# Rank
hhi_df = hhi_df.sort_values(
    "HHI",
    ascending=False
)

# Save
hhi_df.to_csv(
    "data/outputs/reports/sector_hhi.csv",
    index=False
)

print("\nSector HHI Analysis Completed")

print(hhi_df.head())