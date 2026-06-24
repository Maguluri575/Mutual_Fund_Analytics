# Data Dictionary

## Fund Master

| Column       | Data Type | Description             |
| ------------ | --------- | ----------------------- |
| amfi_code    | Integer   | Unique AMFI scheme code |
| fund_house   | Text      | Mutual fund company     |
| scheme_name  | Text      | Scheme name             |
| category     | Text      | Equity/Debt             |
| sub_category | Text      | Scheme category         |

## NAV History

| Column    | Data Type | Description     |
| --------- | --------- | --------------- |
| amfi_code | Integer   | Scheme code     |
| date      | Date      | NAV date        |
| nav       | Float     | Net Asset Value |

## Investor Transactions

| Column           | Data Type | Description            |
| ---------------- | --------- | ---------------------- |
| investor_id      | Text      | Investor identifier    |
| transaction_type | Text      | SIP/Lumpsum/Redemption |
| amount_inr       | Float     | Transaction amount     |

## Scheme Performance

| Column            | Data Type | Description   |
| ----------------- | --------- | ------------- |
| return_1yr_pct    | Float     | 1 Year Return |
| return_3yr_pct    | Float     | 3 Year Return |
| return_5yr_pct    | Float     | 5 Year Return |
| expense_ratio_pct | Float     | Expense Ratio |
