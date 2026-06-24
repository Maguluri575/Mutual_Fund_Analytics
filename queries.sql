-- 1 Top 5 Funds by AUM
SELECT * FROM fact_aum ORDER BY aum_crore DESC LIMIT 5;

-- 2 Average NAV
SELECT AVG(nav) FROM fact_nav;

-- 3 NAV by Month
SELECT strftime('%m', date) AS month, AVG(nav)
FROM fact_nav
GROUP BY month;

-- 4 Transactions Count
SELECT COUNT(*) FROM fact_transactions;

-- 5 Funds with Expense Ratio < 1%
SELECT * FROM fact_performance
WHERE expense_ratio_pct < 1;

-- 6 Highest 1Y Return
SELECT * FROM fact_performance
ORDER BY return_1yr_pct DESC
LIMIT 5;

-- 7 Highest 3Y Return
SELECT * FROM fact_performance
ORDER BY return_3yr_pct DESC
LIMIT 5;

-- 8 Highest 5Y Return
SELECT * FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 5;

-- 9 Total Schemes
SELECT COUNT(*) FROM dim_fund;

-- 10 Fund Houses Count
SELECT COUNT(DISTINCT fund_house)
FROM dim_fund;