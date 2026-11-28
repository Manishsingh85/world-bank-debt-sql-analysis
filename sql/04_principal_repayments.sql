-- ============================================================================
-- 04_principal_repayments.sql
-- Business Question 3: Which countries have the highest principal repayments?
-- ============================================================================

-- Top 10 countries by long-term external debt principal repayments (DT.AMT.DLXF.CD)
SELECT
    country_name,
    country_code,
    ROUND(debt / 1e9, 2) AS principal_repayment_billions_usd
FROM international_debt
WHERE indicator_code = 'DT.AMT.DLXF.CD'
ORDER BY debt DESC
LIMIT 10;
