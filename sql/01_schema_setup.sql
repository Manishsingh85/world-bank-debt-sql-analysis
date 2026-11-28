-- ============================================================================
-- 01_schema_setup.sql
-- Creates the international_debt table and analytical indexes.
-- ============================================================================

DROP TABLE IF EXISTS international_debt;

CREATE TABLE international_debt (
    country_name    VARCHAR(100) NOT NULL,
    country_code    VARCHAR(10)  NOT NULL,
    indicator_name  VARCHAR(255) NOT NULL,
    indicator_code  VARCHAR(50)  NOT NULL,
    debt            NUMERIC(18, 2) NOT NULL
);

CREATE INDEX idx_debt_country ON international_debt (country_name);
CREATE INDEX idx_debt_indicator ON international_debt (indicator_code);
