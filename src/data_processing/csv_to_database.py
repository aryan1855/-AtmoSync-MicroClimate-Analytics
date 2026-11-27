import os
import sys
import pandas as pd

# Project path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

# CSV file path
CSV_PATH = os.path.join(BASE_DIR, "data", "raw", "sensor_readings.csv")

# Database connection import
sys.path.append(os.path.join(BASE_DIR, "src", "database"))

from db_connection import create_connection


def import_csv_to_database():

    try:
        # Read CSV file
        df = pd.read_csv(CSV_PATH)

        print("CSV file loaded successfully!")

        # Check required columns
        required_columns = [
            "container_id",
            "timestamp",
            "temperature",
            "humidity",
            "vibration"
        ]

        if not all(column in df.columns for column in required_columns):
            print("Error: Required columns are missing!")
            return

        # Validate CSV data
        df = df.dropna(subset=required_columns)

        # Convert numeric columns
        numeric_columns = [
            "temperature",
            "humidity",
            "vibration"
        ]

        for column in numeric_columns:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

        # Remove invalid numeric records
        df = df.dropna(subset=numeric_columns)

        # Validate humidity and vibration
        df = df[
            (df["humidity"] >= 0) &
            (df["humidity"] <= 100) &
            (df["vibration"] >= 0)
        ]

        print("CSV data validation completed!")
        print("Valid records:", len(df))

        conn = create_connection()

        if conn:
            cursor = conn.cursor()
            inserted_count = 0
            skipped_count = 0

            for _, row in df.iterrows():

                # Check duplicate records
                cursor.execute("""
                    SELECT reading_id
                    FROM Sensor_Readings
                    WHERE container_id = ?
                    AND timestamp = ?
                """, (
                    row["container_id"],
                    row["timestamp"]
                ))

                existing_record = cursor.fetchone()

                if existing_record:
                    skipped_count += 1
                    continue

                cursor.execute("""
                    INSERT INTO Sensor_Readings
                    (container_id, timestamp, temperature, humidity, vibration)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    row["container_id"],
                    row["timestamp"],
                    row["temperature"],
                    row["humidity"],
                    row["vibration"]
                ))

                inserted_count += 1

            conn.commit()

            print("CSV data inserted successfully!")
            print("New records inserted:", inserted_count)
            print("Duplicate records skipped:", skipped_count)

            conn.close()

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    import_csv_to_database()