# AtmoSync – Python + SQL Module Documentation

## 1. Introduction

The Python + SQL module is responsible for storing, processing, validating, and analyzing data in the AtmoSync project.

It uses Python, Pandas, and SQLite to process simulated IoT sensor readings and perform analytical operations.

The module helps identify abnormal environmental conditions, calculate spoilage risk, and compare commodity prices across different markets.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| SQLite | Database management |
| SQL | Data querying and analysis |
| Pandas | CSV reading and data validation |
| VS Code | Development environment |
| Git & GitHub | Version control |

## 3. Database Structure

The project uses an SQLite database named `atmosync.db`.

The database contains five main tables.

### 3.1 Containers

Stores container and shipment information.

Columns:
- container_id – Primary Key
- commodity_name
- source_location
- destination_location
- shipment_date

### 3.2 Sensor_Readings

Stores environmental sensor readings.

Columns:
- reading_id – Primary Key
- container_id – Foreign Key
- timestamp
- temperature
- humidity
- vibration

### 3.3 Market_Information

Stores market details.

Columns:
- market_id – Primary Key
- market_name
- location

### 3.4 Commodity_Prices

Stores commodity prices for different markets.

Columns:
- price_id – Primary Key
- market_id – Foreign Key
- commodity_name
- price
- currency
- price_date

### 3.5 Analytics_Results

Stores spoilage risk analysis results.

Columns:
- result_id – Primary Key
- container_id – Foreign Key
- risk_score
- risk_level
- estimated_spoilage_hours
- analysis_timestamp

## 4. Python Implementation

### 4.1 Database Connection

File: `src/database/db_connection.py`

Implemented functionality:
- Establishes connection with SQLite.
- Defines the database file path.
- Enables foreign key constraints.
- Handles database connection errors.
- Retrieves database tables and records for testing.

Main function: `create_connection()`

### 4.2 Data Insertion

File: `src/database/insert_data.py`

Implemented functions:

1. `insert_sensor_reading()` – Inserts sensor readings.
2. `insert_market()` – Inserts market information.
3. `insert_commodity_price()` – Inserts commodity prices.
4. `insert_analytics_result()` – Inserts analytics results.

Parameterized SQL queries are used for database insertion.

### 4.3 CSV Data Integration

File: `src/data_processing/csv_to_database.py`

This module imports sensor readings from:

`data/raw/sensor_readings.csv`

Implemented operations:

- Reads CSV data using Pandas.
- Checks required columns.
- Removes records with missing required values.
- Converts temperature, humidity, and vibration into numeric values.
- Removes invalid numeric records.
- Validates humidity between 0 and 100.
- Ensures vibration is non-negative.
- Checks duplicate records using container ID and timestamp.
- Inserts new records into SQLite.
- Skips duplicate records.

### 4.4 SQL Analytics

File: `src/analytics/analytics_queries.py`

Six analytical functions are implemented.

**1. Sensor Summary**

Calculates:
- Average temperature.
- Maximum humidity.
- Minimum humidity.

**2. Abnormal Sensor Readings**

Identifies readings where:
- Temperature > 30°C, OR
- Humidity > 80%.

**3. Container-wise Summary**

Displays:
- Container ID.
- Total sensor readings.
- Average temperature.
- Maximum humidity.
- Minimum humidity.

**4. Market Price Comparison**

Compares Tomato prices across different markets using SQL JOIN operations.

**5. Arbitrage Opportunity**

Identifies:
- Market with the lowest commodity price.
- Market with the highest commodity price.
- Gross price difference.

**6. Spoilage Risk Analysis**

Calculates an illustrative risk score based on average temperature and humidity.

| Condition | Risk Level | Risk Score | Estimated Hours |
|---|---|---:|---:|
| Temperature > 35 OR Humidity > 85 | High | 80 | 12 |
| Temperature > 30 OR Humidity > 80 | Medium | 50 | 36 |
| Otherwise | Low | 25 | 72 |

The calculated results are stored in the `Analytics_Results` table.

**Note:** These are initial rule-based estimates for demonstration, not scientifically validated spoilage predictions.

## 5. Data Flow

```text
CSV Sensor Data
       |
       v
Pandas Data Processing
       |
       v
Data Validation
       |
       v
Duplicate Checking
       |
       v
SQLite Database
       |
       v
SQL Analytics
       |
       v
Spoilage Risk Analysis
       |
       v
Market Arbitrage Analysis
       |
       v
Business Insights
```

## 6. Testing and Results

The CSV integration and validation modules were tested using sample sensor data.

### CSV Import Testing

Initial test:
- New records inserted: 3
- Duplicate records skipped: 2

Repeated import:
- New records inserted: 0
- Duplicate records skipped: 5

This confirmed that previously inserted records were skipped during repeated imports.

### Invalid Data Testing

A test record with humidity = 150 was added to the CSV file.

The validation process removed the invalid record because humidity must be between 0 and 100.

The test was successful.

### Sample Analytics Results

| Metric | Sample Result |
|---|---:|
| Average Temperature | 29.08°C |
| Maximum Humidity | 82% |
| Minimum Humidity | 75% |
| Tomato Price – Nashik | ₹2,500 |
| Tomato Price – Mumbai | ₹2,800 |
| Gross Price Difference | ₹300 |
| Spoilage Risk Score | 25 |
| Risk Level | Low |
| Estimated Spoilage Time | 72 hours |

These results are based on the sample database and are not live market or real-time sensor data.

## 7. How to Run the Module

Open the project folder in VS Code and use the terminal.

Run the following commands from the project root directory.

**Database Connection:**

```bash
python src/database/db_connection.py
```

**CSV Data Import:**

```bash
python src/data_processing/csv_to_database.py
```

**SQL Analytics:**

```bash
python src/analytics/analytics_queries.py
```

Pandas is required for CSV processing.

Install it using:

```bash
python -m pip install pandas
```

## 8. Current Limitations

- The current implementation uses simulated/sample sensor data.
- Spoilage risk calculations use initial rule-based thresholds.
- Estimated spoilage hours are illustrative.
- Arbitrage analysis calculates gross price differences and does not deduct transportation or other expenses.
- CSV validation does not yet include complete timestamp and container ID validation.
- The current module uses batch processing rather than live streaming.

## 9. Future Improvements

- Integrate actual IoT sensor data.
- Improve data validation and error handling.
- Develop scientifically validated spoilage prediction models.
- Include transportation and storage costs in arbitrage calculations.
- Improve analytics and reporting.
- Integrate analytical results with the Power BI dashboard.

## 10. Conclusion

The Python + SQL module provides the data storage, processing, validation, and analytical foundation of the AtmoSync project.

It integrates CSV sensor data with an SQLite database and performs sensor analytics, spoilage risk analysis, and market price comparison.

The implemented module demonstrates how Python and SQL can transform environmental and market data into useful business insights for agricultural logistics.

---

**Project:** AtmoSync – Micro-Climate Arbitrage Analytics  
**Organization:** Infotact Solutions  
**Domain:** Data Analytics  
**Module:** Python + SQL  
**Contributor:** Kalyani Sonawane