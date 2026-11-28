-- ============================================================================
-- 03_top_indebted_countries.sql
-- Business Question 2: Which countries carry the highest total external debt?
-- ============================================================================

-- 1. Top 10 most indebted countries (in Billions USD)
SELECT
    country_name,
    country_code,
    ROUND(SUM(debt) / 1e9, 2) AS total_debt_billions_usd
FROM international_debt
GROUP BY country_name, country_code
ORDER BY total_debt_billions_usd DESC
LIMIT 10;

-- 2. Top 5 debt indicators for the #1 debtor nation (China)
SELECT
    indicator_code,
    indicator_name,
    ROUND(debt / 1e9, 2) AS debt_billions_usd
FROM international_debt
WHERE country_name = 'China'
ORDER BY debt DESC
LIMIT 5;
