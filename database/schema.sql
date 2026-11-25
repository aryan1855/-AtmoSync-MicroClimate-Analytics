-- AtmoSync Database Schema

PRAGMA foreign_keys = ON;

-- 1. Containers Table
CREATE TABLE IF NOT EXISTS Containers (
    container_id TEXT PRIMARY KEY,
    commodity_name TEXT NOT NULL,
    source_location TEXT,
    destination_location TEXT,
    shipment_date TEXT
);

-- 2. Sensor Readings Table
CREATE TABLE IF NOT EXISTS Sensor_Readings (
    reading_id INTEGER PRIMARY KEY AUTOINCREMENT,
    container_id TEXT NOT NULL,
    timestamp TEXT NOT NULL,
    temperature REAL,
    humidity REAL,
    vibration REAL,
    FOREIGN KEY (container_id)
        REFERENCES Containers(container_id)
);

-- 3. Market Information Table
CREATE TABLE IF NOT EXISTS Market_Information (
    market_id INTEGER PRIMARY KEY AUTOINCREMENT,
    market_name TEXT NOT NULL,
    location TEXT
);

-- 4. Commodity Prices Table
CREATE TABLE IF NOT EXISTS Commodity_Prices (
    price_id INTEGER PRIMARY KEY AUTOINCREMENT,
    market_id INTEGER NOT NULL,
    commodity_name TEXT NOT NULL,
    price REAL NOT NULL,
    currency TEXT DEFAULT 'INR',
    price_date TEXT,
    FOREIGN KEY (market_id)
        REFERENCES Market_Information(market_id)
);

-- 5. Analytics Results Table
CREATE TABLE IF NOT EXISTS Analytics_Results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    container_id TEXT NOT NULL,
    risk_score REAL,
    risk_level TEXT,
    estimated_spoilage_hours REAL,
    analysis_timestamp TEXT,
    FOREIGN KEY (container_id)
        REFERENCES Containers(container_id)
);
SELECT name FROM sqlite_master
WHERE type = 'table';