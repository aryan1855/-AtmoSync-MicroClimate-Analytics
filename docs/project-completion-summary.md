# AtmoSync – Micro-Climate Arbitrage Analytics (Internship Project Summary)

## 1. Project Overview
- **Project:** AtmoSync – Micro-Climate Arbitrage Analytics
- **Organization:** Infotact Solutions
- **Pipeline Type:** Simulated batch-based IoT analytics pipeline (not a real-time streaming system)
- **Commodity Focus:** Avocado prototype analysis (config/avocado_thresholds.json)

## 2. Key Technical Limitations
- No physical IoT sensors are connected; containers (C001, C002, C003) are simulated mappings over 405,184 telemetry records.
- Vibration values are synthetically generated (uniform 0.1 to 3.0, seed 42).
- Spoilage risk scores reflect environmental deviation percentages, not actual spoilage probabilities.
- Shelf-life degradation uses a preliminary Q10 prototype model (Q10 = 2.75, reference 22 days at 10°C, empirical validity 7–25°C) assuming zero initial degradation.
- Market prices, distances, transit times, and transport costs in mock_market_data.csv are mock inputs.
- config_loader.py defaults to Tomato (Firm-Ripe), while the Avocado workflow uses Avocado parameters.

## 3. Implemented Components & Results
- **Data Cleaning & EDA:** src/data_processing/data_cleaner.py, notebooks/data_processing_eda.py (405,184 rows).
- **Spoilage, Degradation & Arbitrage:**
  - C001: 100.00 HIGH risk, 126.11% degradation, 0.00 h remaining -> no feasible market.
  - C002: 99.92 HIGH risk, 82.79% degradation, 35.82 h remaining -> Market_B recommended (Rs. 135/kg net value, 24 h transit).
  - C003: 99.18 HIGH risk, 42.94% degradation, remaining hours unavailable (OUTSIDE_VALIDATION_RANGE at 26.6°C) -> no feasible market.
- **SQLite Database:** database/atmosync.db loaded via src/data_processing/load_sqlite.py and queried via src/data_processing/sql_queries.py.
- **End-to-End Pipeline & Tests:** src/pipeline.py and tests/test_pipeline.py.
- **Power BI Exports:** dashboard/powerbi/pbi_container_overview.csv and pbi_arbitrage_analysis.csv via src/data_processing/export_powerbi_data.py.
