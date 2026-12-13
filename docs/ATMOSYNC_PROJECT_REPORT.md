# AtmoSync – Micro-Climate Arbitrage Analytics
**Project Type:** Data Analytics & Business Intelligence Prototype (Batch Processing)  
**Repository:** https://github.com/aryan1855/-AtmoSync-MicroClimate-Analytics  
**Tech Stack:** Python (Pandas, NumPy), SQLite, Power BI Desktop, Git/GitHub  

---

## 1. Executive Summary
AtmoSync is an end-to-end batch analytics prototype designed to monitor cold-chain micro-climate conditions, quantify spoilage risk, estimate remaining shelf life, and recommend profitable market routing (arbitrage) for perishable avocado shipments across three simulated containers (`C001`, `C002`, and `C003`). The pipeline processes **405,184** telemetry records, persists structured results in an indexed SQLite database (`database/atmosync.db`), runs automated validation checks, and delivers interactive visual reporting via a 5-page Power BI dashboard (`dashboard/powerbi/AtmoSync_Dashboard.pbix`).

---

## 2. Problem Statement & Objectives
Perishable agricultural commodities such as avocados suffer rapid quality degradation and financial loss when exposed to temperature fluctuations, suboptimal humidity, or transit delays. Traditional cold-chain monitoring often captures raw sensor logs without translating them into remaining shelf-life estimates or market-level routing decisions.

**Core Objectives:**
1. Simulate and clean multi-container micro-climate telemetry (`temperature`, `humidity`, `vibration`).
2. Store and query large-scale telemetry efficiently using relational SQLite tables and indexes.
3. Quantify threshold exposure hours, spoilage risk scores, and shelf-life degradation within validated operating limits (`7–25°C`).
4. Evaluate net market value per kg after transport costs and transit time feasibility to recommend optimal target markets.
5. Present actionable insights in a structured 5-page Power BI dashboard.

---

## 3. Scope, Assumptions & Key Limitations
To maintain analytical transparency, the prototype explicitly documents the following boundaries:
- **Batch-Based Simulation (No Live IoT Hardware):** Telemetry is processed in batch mode from historical/simulated datasets (`data/raw/iot_telemetry_data.csv`); no live streaming IoT sensors are connected.
- **Synthetic Vibration Data:** Mechanical vibration readings are synthetically generated (`np.random.seed(42)`) to simulate transit stress.
- **Mock Market Dataset:** Market prices (`₹/kg`), distances (`km`), transit times (`hours`), and logistics costs in `data/processed/mock_market_data.csv` are mock figures created for prototype evaluation.
- **Validated Model Bounds (`7–25°C`):** Shelf-life degradation modeling enforces validated temperature boundaries (`7–25°C`). Containers outside this range are flagged (`OUTSIDE_VALIDATION_RANGE`) rather than producing unvalidated shelf-life predictions.

---

## 4. System Architecture & Pipeline Workflow
1. **Data Simulation & Ingestion (`src/iot_simulator/data_generator.py`):** Maps device streams to container IDs (`C001`, `C002`, `C003`), converts Unix timestamps, and generates synthetic vibration features.
2. **Data Cleaning & Validation (`src/data_processing/data_cleaner.py`, `src/spoilage_analysis/check_sampling_intervals.py`, `validate_time_gaps.py`):** Handles missing/duplicate values, verifies sampling intervals, and inspects time gaps.
3. **SQLite Persistence & SQL Analytics (`src/data_processing/load_sqlite.py`, `src/data_processing/sql_queries.py`, `database/atmosync.db`):** Loads all `405,184` cleaned records into SQLite with container/timestamp indexing and executes aggregate SQL queries.
4. **Spoilage, Shelf-Life & Arbitrage Analytics (`src/spoilage_analysis/`):**
   - `exposure_analyzer.py`: Computes cumulative exposure hours outside safe temperature and humidity thresholds.
   - `risk_analyzer.py` & `risk_scorer.py`: Computes numerical risk scores and assigns severity levels (`HIGH`).
   - `degradation_model.py`: Estimates cumulative degradation percentage and remaining shelf life in hours.
   - `arbitrage_engine.py`: Calculates net market value per kg (`market_price - transport_cost`), checks transit time against remaining shelf life, and outputs `RECOMMENDED` vs. non-feasible routes.
5. **Pipeline Runner & Verification (`src/pipeline.py`, `tests/test_pipeline.py`):** Executes the end-to-end batch workflow and validates outputs via automated tests.
6. **BI Export & Visualization (`src/data_processing/export_powerbi_data.py`, `dashboard/powerbi/AtmoSync_Dashboard.pbix`):** Exports summary tables (`pbi_container_overview.csv`, `pbi_arbitrage_analysis.csv`) into a 5-page Power BI report.

---

## 5. Key Results & Findings
- **Dataset Scale:** `405,184` total sensor readings across `3` containers (`C001`, `C002`, `C003`), with overall mean temperature `~22.56°C` and mean humidity `~62.72%`.
- **Spoilage Risk:** All three simulated containers recorded elevated threshold exposure, resulting in `HIGH` spoilage risk classifications.
- **Shelf-Life Modeling:** Container `C002` remained within validated model bounds and retained an estimated `35.82` hours of shelf life, whereas out-of-range thermal exposure in `C003` triggered `OUTSIDE_VALIDATION_RANGE` status.
- **Arbitrage Recommendation:** Combining remaining shelf life with mock market pricing and transit duration identified **`C002` -> `Market_B`** (`₹135/kg` net market value, `time_feasible = True`) as **`RECOMMENDED`**.

---

## 6. Version Control & Branch Integration
Development followed a modular Git feature-branch workflow integrated into `main`:
- `python-iot-data-generation`: IoT telemetry simulator and module documentation.
- `pandas-numpy`: Data cleaning, EDA (`docs/reports/data-processing-eda.md`), risk/degradation/arbitrage engines, batch runner (`src/pipeline.py`), and unit tests (`tests/test_pipeline.py`).
- `python-sql`: SQLite database schema/loader (`load_sqlite.py`), analytical queries (`sql_queries.py`), and `database/atmosync.db`.
- `powerbi-dashboard`: Power BI CSV exporter (`export_powerbi_data.py`), 5-page dashboard (`AtmoSync_Dashboard.pbix`), and project summary documentation.
- `main`: Final consolidated codebase pushed to GitHub.
