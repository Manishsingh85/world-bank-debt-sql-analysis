-- ============================================================================
-- 02_exploratory_overview.sql
-- Business Question 1: What is the overall scope and total global debt?
-- ============================================================================

-- 1. Dataset coverage: total rows, distinct countries, distinct indicators
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT country_name) AS total_countries,
    COUNT(DISTINCT indicator_code) AS total_indicators
FROM international_debt;

-- 2. Total international debt across all 124 countries (in Billions USD)
SELECT
    ROUND(SUM(debt) / 1e9, 2) AS total_global_debt_billions_usd
FROM international_debt;
