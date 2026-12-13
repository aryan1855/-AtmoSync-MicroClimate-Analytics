"""
AtmoSync - End-to-End Batch Pipeline Runner

Runs existing processing, spoilage/degradation/arbitrage scripts,
and syncs results into SQLite (database/atmosync.db).
"""

import subprocess
import sys
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent


def run_step(relative_script: str) -> None:
    script_path = ROOT_DIR / relative_script
    if not script_path.exists():
        raise FileNotFoundError(f"Script not found: {script_path}")

    print(f"\n>>> Running {relative_script}")
    result = subprocess.run([sys.executable, str(script_path)], cwd=ROOT_DIR)
    if result.returncode != 0:
        raise RuntimeError(f"Step failed ({result.returncode}): {relative_script}")


def run_pipeline() -> None:
    steps = [
        "src/data_processing/data_cleaner.py",
        "src/spoilage_analysis/exposure_analyzer.py",
        "src/spoilage_analysis/risk_scorer.py",
        "src/spoilage_analysis/degradation_model.py",
        "src/spoilage_analysis/arbitrage_engine.py",
        "src/data_processing/load_sqlite.py",
    ]
    for step in steps:
        run_step(step)
    print("\n=== ATMOSYNC END-TO-END PIPELINE COMPLETED ===")


if __name__ == "__main__":
    run_pipeline()
