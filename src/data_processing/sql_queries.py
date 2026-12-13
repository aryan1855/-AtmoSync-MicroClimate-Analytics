"""
AtmoSync - SQL Analytics Queries for SQLite (database/atmosync.db)
"""

from pathlib import Path
import sqlite3
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[2]
DB_PATH = ROOT_DIR / "database" / "atmosync.db"


QUERIES = {
    "container_sensor_summary": """
        SELECT
            container_id,
            COUNT(*) AS total_readings,
            ROUND(AVG(temperature), 2) AS avg_temp_c,
            ROUND(AVG(humidity), 2) AS avg_humidity_pct,
            ROUND(AVG(vibration), 2) AS avg_vibration,
            MIN(timestamp) AS start_ts,
            MAX(timestamp) AS end_ts
        FROM sensor_readings
        GROUP BY container_id
        ORDER BY container_id;
    """,
    "container_health_and_arbitrage": """
        SELECT
            d.container_id,
            r.risk_score,
            r.risk_level,
            d.degradation_percent,
            d.remaining_hours_estimate,
            d.model_status,
            a.market_name AS recommended_market,
            a.net_market_value_per_kg AS recommended_net_value
        FROM degradation_reports d
        LEFT JOIN spoilage_risk_reports r
            ON d.container_id = r.container_id
        LEFT JOIN arbitrage_reports a
            ON d.container_id = a.container_id
           AND a.recommendation = 'RECOMMENDED'
        ORDER BY d.container_id;
    """,
}


def run_sql_analytics() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)
    try:
        for name, sql in QUERIES.items():
            print(f"\n--- {name} ---")
            df = pd.read_sql_query(sql, conn)
            print(df.to_string(index=False))
    finally:
        conn.close()


if __name__ == "__main__":
    run_sql_analytics()
