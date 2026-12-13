from pathlib import Path
import sqlite3
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[2]
DB_PATH = ROOT_DIR / "database" / "atmosync.db"
PROCESSED_DIR = ROOT_DIR / "data" / "processed"

def load_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    try:
        tables = {
            "sensor_readings": PROCESSED_DIR / "processed_sensor_data.csv",
            "market_data": PROCESSED_DIR / "mock_market_data.csv",
            "spoilage_risk_reports": PROCESSED_DIR / "avocado_spoilage_risk_report.csv",
            "degradation_reports": PROCESSED_DIR / "avocado_degradation_report.csv",
            "arbitrage_reports": PROCESSED_DIR / "avocado_arbitrage_report.csv",
        }
        for table_name, csv_path in tables.items():
            df = pd.read_csv(csv_path)
            df.to_sql(table_name, conn, if_exists="replace", index=False, chunksize=10000)
            count = conn.execute(f"SELECT COUNT(*) FROM {table_name};").fetchone()[0]
            print(f"{table_name}: {count} rows saved")

        conn.execute("CREATE INDEX IF NOT EXISTS idx_sensor_container_ts ON sensor_readings(container_id, timestamp);")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_market_container ON market_data(container_id);")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_arbitrage_container ON arbitrage_reports(container_id);")
        conn.commit()
        print("Done! Database created at:", DB_PATH)
    finally:
        conn.close()

if __name__ == "__main__":
    load_database()
