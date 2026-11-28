-- ============================================================================
-- 06_debt_concentration.sql
-- Business Question 5: How concentrated is global debt among top borrowers?
-- ============================================================================

-- Top 10 countries' share of total global external debt using Window Functions
WITH country_totals AS (
    SELECT
        country_name,
        SUM(debt) AS country_debt
    FROM international_debt
    GROUP BY country_name
),
ranked_countries AS (
    SELECT
        country_name,
        country_debt,
        SUM(country_debt) OVER () AS global_debt,
        ROW_NUMBER() OVER (ORDER BY country_debt DESC) AS debt_rank
    FROM country_totals
)
SELECT
    COUNT(*) AS top_n_countries,
    ROUND(SUM(country_debt) / 1e9, 2) AS top_n_debt_billions_usd,
    ROUND(MAX(global_debt) / 1e9, 2) AS global_debt_billions_usd,
    ROUND(100.0 * SUM(country_debt) / MAX(global_debt), 2) AS pct_share_of_global_debt
FROM ranked_countries
WHERE debt_rank <= 10;
