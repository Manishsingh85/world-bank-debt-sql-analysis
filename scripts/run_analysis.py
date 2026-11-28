"""Executes all World Bank Debt SQL modules on SQLite and exports docs/insights_summary.md."""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "international_debt.csv"
SQL_DIR = BASE_DIR / "sql"
OUT_MD = BASE_DIR / "docs" / "insights_summary.md"


def split_sql_statements(sql_text: str) -> list[str]:
    """Split SQL file into executable statements, stripping comment-only blocks."""
    cleaned_lines = [
        line for line in sql_text.splitlines()
        if not line.strip().startswith("--")
    ]
    joined = "\n".join(cleaned_lines)
    return [stmt.strip() for stmt in joined.split(";") if stmt.strip()]


def format_markdown_table(headers: list[str], rows: list[tuple]) -> str:
    header_line = "| " + " | ".join(headers) + " |"
    sep_line = "| " + " | ".join(["---"] * len(headers)) + " |"
    body = ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join([header_line, sep_line, *body])


def run_query(conn: sqlite3.Connection, sql: str) -> tuple[list[str], list[tuple]]:
    cur = conn.execute(sql)
    headers = [desc[0] for desc in cur.description]
    rows = cur.fetchall()
    return headers, rows


def main() -> None:
    conn = sqlite3.connect(":memory:")

    # 1. Setup schema
    schema_sql = (SQL_DIR / "01_schema_setup.sql").read_text(encoding="utf-8")
    conn.executescript(schema_sql)

    # 2. Load CSV
    with DATA_PATH.open("r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        rows = [
            (r["country_name"], r["country_code"], r["indicator_name"], r["indicator_code"], float(r["debt"]))
            for r in reader
        ]
    conn.executemany(
        "INSERT INTO international_debt (country_name, country_code, indicator_name, indicator_code, debt) VALUES (?, ?, ?, ?, ?)",
        rows,
    )

    # 3. Execute business-question SQL files
    overview_stmts = split_sql_statements((SQL_DIR / "02_exploratory_overview.sql").read_text(encoding="utf-8"))
    cov_h, cov_r = run_query(conn, overview_stmts[0])
    tot_h, tot_r = run_query(conn, overview_stmts[1])

    top_stmts = split_sql_statements((SQL_DIR / "03_top_indebted_countries.sql").read_text(encoding="utf-8"))
    top10_h, top10_r = run_query(conn, top_stmts[0])
    china_h, china_r = run_query(conn, top_stmts[1])

    princ_stmts = split_sql_statements((SQL_DIR / "04_principal_repayments.sql").read_text(encoding="utf-8"))
    princ_h, princ_r = run_query(conn, princ_stmts[0])

    ind_stmts = split_sql_statements((SQL_DIR / "05_indicator_analysis.sql").read_text(encoding="utf-8"))
    ind_h, ind_r = run_query(conn, ind_stmts[0])

    conc_stmts = split_sql_statements((SQL_DIR / "06_debt_concentration.sql").read_text(encoding="utf-8"))
    conc_h, conc_r = run_query(conn, conc_stmts[0])

    # Assertions
    total_records, total_countries, total_indicators = cov_r[0]
    assert total_countries == 124, f"Expected 124 countries, got {total_countries}"
    assert total_indicators == 25, f"Expected 25 indicators, got {total_indicators}"
    assert top10_r[0][0] == "China" and top10_r[0][2] == 285.8, f"Unexpected top debtor: {top10_r[0]}"

    global_debt_b = tot_r[0][0]
    top10_share_pct = conc_r[0][3]

    print(f"[DB] Loaded {total_records} rows ({total_countries} countries, {total_indicators} indicators)")
    print(f"[TOP DEBTOR] {top10_r[0][0]}: ${top10_r[0][2]:.2f}B")
    print(f"[CONCENTRATION] Top 10 countries hold {top10_share_pct}% of total global debt (${global_debt_b}B)")

    # 4. Export docs/insights_summary.md
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    md = f"""# World Bank International Debt — Insights Summary

## Executive Highlights
- **Dataset Coverage:** **{total_countries} countries** across **{total_indicators} macroeconomic debt indicators** (**{total_records:,}** records).
- **Total Global External Debt:** **${global_debt_b:,.2f} Billion USD**.
- **Top Debtor Nation:** **China** ranks #1 at **${top10_r[0][2]:.2f} Billion USD**, followed by **{top10_r[1][0]}** (${top10_r[1][2]:.2f}B) and **{top10_r[2][0]}** (${top10_r[2][2]:.2f}B).
- **Debt Concentration:** The **top 10 debtor nations** account for **{top10_share_pct}%** of total global external debt in the dataset.

---

## 1. Top 10 Most Indebted Countries
{format_markdown_table(top10_h, top10_r)}

---

## 2. China — Top 5 Debt Indicators
{format_markdown_table(china_h, china_r)}

---

## 3. Highest Long-Term Principal Repayments (`DT.AMT.DLXF.CD`)
{format_markdown_table(princ_h, princ_r)}

---

## 4. Average Debt by Macroeconomic Indicator (Top 10)
{format_markdown_table(ind_h, ind_r)}

---

## 5. Global Debt Concentration (Top 10 Share)
{format_markdown_table(conc_h, conc_r)}
"""
    OUT_MD.write_text(md, encoding="utf-8")
    print(f"[DONE] Exported analytical report to {OUT_MD}")


if __name__ == "__main__":
    main()
