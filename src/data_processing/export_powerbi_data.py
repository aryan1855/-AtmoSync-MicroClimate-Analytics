"""
Exports clean summary CSV tables from database/atmosync.db
into dashboard/powerbi/ for easy Power BI import.
"""

from pathlib import Path
import sqlite3
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[2]
DB_PATH = ROOT_DIR / "database" / "atmosync.db"
EXPORT_DIR = ROOT_DIR / "dashboard" / "powerbi"


def export_for_powerbi() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")

    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    try:
        container_summary = pd.read_sql_query(
            """
            SELECT
                s.container_id,
                COUNT(*) AS total_readings,
                ROUND(AVG(s.temperature), 2) AS avg_temperature_c,
                ROUND(AVG(s.humidity), 2) AS avg_humidity_pct,
                ROUND(AVG(s.vibration), 2) AS avg_vibration,
                ROUND(MIN(s.temperature), 2) AS min_temperature_c,
                ROUND(MAX(s.temperature), 2) AS max_temperature_c,
                r.risk_score,
                r.risk_level,
                r.temperature_exposure_hours,
                r.humidity_exposure_hours,
                d.modeled_exposure_hours,
                d.degradation_percent,
                d.remaining_hours_estimate,
                d.model_status
            FROM sensor_readings s
            LEFT JOIN spoilage_risk_reports r
                ON s.container_id = r.container_id
            LEFT JOIN degradation_reports d
                ON s.container_id = d.container_id
            GROUP BY s.container_id
            ORDER BY s.container_id;
            """,
            conn,
        )

        arbitrage_view = pd.read_sql_query(
            """
            SELECT *
            FROM arbitrage_reports
            ORDER BY container_id, market_name;
            """,
            conn,
        )

        container_summary.to_csv(EXPORT_DIR / "pbi_container_overview.csv", index=False)
        arbitrage_view.to_csv(EXPORT_DIR / "pbi_arbitrage_analysis.csv", index=False)
        print("Exported Power BI CSV files to:", EXPORT_DIR)
    finally:
        conn.close()


if __name__ == "__main__":
    export_for_powerbi()
