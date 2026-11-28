-- ============================================================================
-- 05_indicator_analysis.sql
-- Business Question 4: What is the average debt across each indicator?
-- ============================================================================

-- Average and total debt per macroeconomic indicator (Top 10 by average)
SELECT
    indicator_code,
    indicator_name,
    COUNT(DISTINCT country_name) AS countries_reporting,
    ROUND(AVG(debt) / 1e9, 3) AS avg_debt_billions_usd,
    ROUND(SUM(debt) / 1e9, 2) AS total_debt_billions_usd
FROM international_debt
GROUP BY indicator_code, indicator_name
ORDER BY avg_debt_billions_usd DESC
LIMIT 10;
