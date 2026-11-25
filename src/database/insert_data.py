import sqlite3
from datetime import datetime
from db_connection import create_connection


def insert_sensor_reading(container_id, temperature, humidity, vibration):

    conn = create_connection()

    if conn:
        try:
            cursor = conn.cursor()

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cursor.execute("""
                INSERT INTO Sensor_Readings
                (container_id, timestamp, temperature, humidity, vibration)
                VALUES (?, ?, ?, ?, ?)
            """, (container_id, timestamp, temperature, humidity, vibration))

            conn.commit()
            print("Sensor reading inserted successfully!")

        except sqlite3.Error as e:
            print("Error inserting sensor data:", e)

        finally:
            conn.close()

def insert_market(market_name, location):

    conn = create_connection()

    if conn:
        try:
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO Market_Information
                (market_name, location)
                VALUES (?, ?)
            """, (market_name, location))

            conn.commit()
            print("Market information inserted successfully!")

        except sqlite3.Error as e:
            print("Error inserting market data:", e)

        finally:
            conn.close()

def insert_commodity_price(market_id, commodity_name, price, currency, price_date):

    conn = create_connection()

    if conn:
        try:
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO Commodity_Prices
                (market_id, commodity_name, price, currency, price_date)
                VALUES (?, ?, ?, ?, ?)
            """, (market_id, commodity_name, price, currency, price_date))

            conn.commit()
            print("Commodity price inserted successfully!")

        except sqlite3.Error as e:
            print("Error inserting commodity price:", e)

        finally:
            conn.close()

def insert_analytics_result(container_id, risk_score, risk_level, spoilage_hours):

    conn = create_connection()

    if conn:
        try:
            cursor = conn.cursor()

            analysis_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cursor.execute("""
                INSERT INTO Analytics_Results
                (container_id, risk_score, risk_level,
                 estimated_spoilage_hours, analysis_timestamp)
                VALUES (?, ?, ?, ?, ?)
            """, (container_id, risk_score, risk_level,
                  spoilage_hours, analysis_time))

            conn.commit()
            print("Analytics result inserted successfully!")

        except sqlite3.Error as e:
            print("Error inserting analytics result:", e)

        finally:
            conn.close()

if __name__ == "__main__":
    print("AtmoSync database functions are ready.")