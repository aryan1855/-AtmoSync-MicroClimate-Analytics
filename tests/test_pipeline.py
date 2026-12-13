"""
Unit tests for AtmoSync pipeline outputs and SQLite database.
"""

from pathlib import Path
import sqlite3
import unittest
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "database" / "atmosync.db"
PROCESSED_DIR = ROOT_DIR / "data" / "processed"


class TestAtmoSyncPipeline(unittest.TestCase):
    def test_processed_reports_exist(self):
        expected_files = [
            "processed_sensor_data.csv",
            "mock_market_data.csv",
            "avocado_spoilage_risk_report.csv",
            "avocado_degradation_report.csv",
            "avocado_arbitrage_report.csv",
        ]
        for fname in expected_files:
            self.assertTrue((PROCESSED_DIR / fname).exists(), f"Missing {fname}")

    def test_arbitrage_c002_recommends_market_b(self):
        arb = pd.read_csv(PROCESSED_DIR / "avocado_arbitrage_report.csv")
        c002_rec = arb[(arb["container_id"] == "C002") & (arb["recommendation"] == "RECOMMENDED")]
        self.assertEqual(len(c002_rec), 1)
        self.assertEqual(c002_rec.iloc[0]["market_name"], "Market_B")
        self.assertAlmostEqual(float(c002_rec.iloc[0]["net_market_value_per_kg"]), 135.0)

    def test_sqlite_database_counts(self):
        self.assertTrue(DB_PATH.exists(), "database/atmosync.db does not exist")
        conn = sqlite3.connect(DB_PATH)
        try:
            sensor_count = conn.execute("SELECT COUNT(*) FROM sensor_readings").fetchone()[0]
            arb_count = conn.execute("SELECT COUNT(*) FROM arbitrage_reports").fetchone()[0]
            self.assertEqual(sensor_count, 405184)
            self.assertEqual(arb_count, 9)
        finally:
            conn.close()


if __name__ == "__main__":
    unittest.main()
