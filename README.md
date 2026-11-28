# World Bank International Debt — SQL Exploratory & Financial Analysis

SQL-based exploratory and financial analysis of **World Bank International Debt Statistics** across **124 countries** and **25 macroeconomic debt indicators**, structured by business question to surface top debtor nations, principal repayment burdens, indicator averages, and global debt concentration.

---

## Business Problem

Macroeconomic analysts and sovereign risk teams need to evaluate how international debt is distributed across developing and emerging economies. Raw World Bank debt tables contain thousands of country-indicator rows across bilateral, multilateral, bond, and commercial categories, making it difficult to quickly answer:
- Which countries carry the largest total external debt burden?
- Which nations face the highest immediate principal repayment obligations?
- Which debt categories/indicators dominate global borrowing on average?
- How concentrated is global debt among the top 10 debtor nations?

---

## Architecture & Analytical Workflow

```mermaid
flowchart LR
    RAW["data/international_debt.csv<br/>(124 Countries × 25 Indicators)"] --> SCHEMA["sql/01_schema_setup.sql<br/>Relational Table + Indexes"]
    SCHEMA --> Q1["02_exploratory_overview.sql<br/>Global Totals & Coverage"]
    SCHEMA --> Q2["03_top_indebted_countries.sql<br/>Country Rankings & China Breakdown"]
    SCHEMA --> Q3["04_principal_repayments.sql<br/>Principal Repayment Leaders"]
    SCHEMA --> Q4["05_indicator_analysis.sql<br/>Average Debt per Indicator"]
    SCHEMA --> Q5["06_debt_concentration.sql<br/>Top-10 Pareto Concentration"]
    Q1 & Q2 & Q3 & Q4 & Q5 --> INSIGHTS["docs/insights_summary.md<br/>Executive Findings"]
```

---

## Tech Stack

| Component | Technology |
| :--- | :--- |
| **Query Engine** | SQL (PostgreSQL / SQLite compatible CTEs, Window Functions, Aggregations) |
| **Dataset** | Structured World Bank International Debt Statistics (`124` countries, `25` indicators) |
| **Automation & Reporting** | Python 3 (stdlib `sqlite3`, `csv`) |

---

## Repository Structure

```text
world-bank-debt-sql-analysis/
├── data/
│   └── international_debt.csv        # 124 countries × 25 debt indicators
├── sql/
│   ├── 01_schema_setup.sql           # Table DDL and query optimization indexes
│   ├── 02_exploratory_overview.sql   # Distinct countries, indicators, total debt
│   ├── 03_top_indebted_countries.sql # Top 10 debtor nations + China indicator breakdown
│   ├── 04_principal_repayments.sql   # Highest principal repayments (DT.AMT.DLXF.CD)
│   ├── 05_indicator_analysis.sql     # Average debt & coverage by indicator
│   └── 06_debt_concentration.sql     # Top-10 debt concentration % (window functions)
├── scripts/
│   ├── generate_debt_dataset.py      # Reproducible dataset generator
│   └── run_analysis.py               # Executes all SQL modules & exports docs/insights_summary.md
├── docs/
│   └── insights_summary.md           # Key analytical findings & tables
├── LICENSE
└── README.md
```

---

## Key Metrics & Results

- **Coverage:** **124 countries** analyzed across **25 macroeconomic debt indicators** (`3,100` country-indicator records).
- **Top Debtor Nation:** **China** leads global external debt in the dataset at **\$285.8B**, followed by Brazil, India, Indonesia, and Mexico.
- **Debt Concentration:** The top 10 debtor nations account for a disproportionate share of total global debt (computed dynamically via window functions in `06_debt_concentration.sql`).
- **Actionable Output:** Automated pipeline exports formatted tables and executive takeaways to [docs/insights_summary.md](docs/insights_summary.md).

---

## Setup & Execution Instructions

```bash
# 1. (Optional) Regenerate the 124-country × 25-indicator dataset
python3 scripts/generate_debt_dataset.py

# 2. Execute all SQL analytical modules & generate docs/insights_summary.md
python3 scripts/run_analysis.py
```

---

## Sample Output

```text
[DB] Loaded 3100 rows (124 countries, 25 indicators)
[TOP DEBTOR] China: $285.80B
[CONCENTRATION] Top 10 countries hold 53.6% of total global debt
[DONE] Exported analytical report to docs/insights_summary.md
```
