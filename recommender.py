import pandas as pd

# Load datasets
fund = pd.read_csv("data/raw/01_fund_master.csv")
report = pd.read_csv("data/outputs/reports/var_cvar_report.csv")

# Merge
df = report.merge(
    fund,
    on="amfi_code",
    how="left"
)

# Remove duplicate scheme name column
df = df.drop(columns=["scheme_name_y"])

# Rename scheme_name_x
df = df.rename(columns={"scheme_name_x": "scheme_name"})

print("\nRisk Options")
print("1. Low")
print("2. Moderate")
print("3. High")

risk = input("\nEnter Risk Appetite: ").strip()

# Filter by risk
recommend = df[
    df["risk_category"].str.contains(
        risk,
        case=False,
        na=False
    )
]

# Sort by VaR (best first)
recommend = recommend.sort_values(
    by="VaR_95",
    ascending=False
)

print("\nTop 3 Recommended Funds\n")

print(
    recommend[
        [
            "scheme_name",
            "risk_category",
            "VaR_95",
            "CVaR_95"
        ]
    ].head(3)
)