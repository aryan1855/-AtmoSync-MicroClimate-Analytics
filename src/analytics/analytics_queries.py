import os
import sys
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

sys.path.append(os.path.join(BASE_DIR, "src", "database"))

from db_connection import create_connection


def show_sensor_summary():

    conn = create_connection()

    if conn:
        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    AVG(temperature),
                    MAX(humidity),
                    MIN(humidity)
                FROM Sensor_Readings
            """)

            result = cursor.fetchone()

            print("\nSensor Analytics Summary")
            print("------------------------")
            print("Average Temperature:", result[0])
            print("Maximum Humidity:", result[1])
            print("Minimum Humidity:", result[2])

        except Exception as e:
            print("Analytics Error:", e)

        finally:
            conn.close()

def show_abnormal_readings():

    conn = create_connection()

    if conn:
        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT *
                FROM Sensor_Readings
                WHERE temperature > 30 OR humidity > 80
            """)

            results = cursor.fetchall()

            print("\nAbnormal Sensor Readings")
            print("------------------------")

            for row in results:
                print(row)

            if not results:
                print("No abnormal readings found.")

        except Exception as e:
            print("Analytics Error:", e)

        finally:
            conn.close()

def show_container_summary():

    conn = create_connection()

    if conn:
        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    container_id,
                    COUNT(*) AS Total_Readings,
                    AVG(temperature) AS Average_Temperature,
                    MAX(humidity) AS Maximum_Humidity,
                    MIN(humidity) AS Minimum_Humidity
                FROM Sensor_Readings
                GROUP BY container_id
            """)

            results = cursor.fetchall()

            print("\nContainer-wise Analytics")
            print("------------------------")

            for row in results:
                print(row)

        except Exception as e:
            print("Analytics Error:", e)

        finally:
            conn.close()

def show_market_price_comparison():

    conn = create_connection()

    if conn:
        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    m.market_name,
                    m.location,
                    cp.commodity_name,
                    cp.price,
                    cp.currency
                FROM Commodity_Prices cp
                JOIN Market_Information m
                ON cp.market_id = m.market_id
                WHERE cp.commodity_name = 'Tomato'
                ORDER BY cp.price
            """)

            results = cursor.fetchall()

            print("\nMarket Price Comparison")
            print("-----------------------")

            for row in results:
                print(row)

            if results:
                prices = [row[3] for row in results]
                difference = max(prices) - min(prices)

                print("\nTomato Price Difference:", difference)
            else:
                print("No Tomato price data found.")

        except Exception as e:
            print("Analytics Error:", e)

        finally:
            conn.close()

def show_arbitrage_opportunity():

    conn = create_connection()

    if conn:
        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    m.market_name,
                    m.location,
                    cp.price
                FROM Commodity_Prices cp
                JOIN Market_Information m
                ON cp.market_id = m.market_id
                WHERE cp.commodity_name = 'Tomato'
            """)

            results = cursor.fetchall()

            print("\nArbitrage Opportunity")
            print("---------------------")

            if len(results) >= 2:

                buy_market = min(results, key=lambda x: x[2])
                sell_market = max(results, key=lambda x: x[2])

                difference = sell_market[2] - buy_market[2]

                print("Buy Market:", buy_market[0])
                print("Buy Price:", buy_market[2])

                print("Sell Market:", sell_market[0])
                print("Sell Price:", sell_market[2])

                print("Gross Price Difference:", difference)

            else:
                print("Not enough market data.")

        except Exception as e:
            print("Arbitrage Error:", e)

        finally:
            conn.close()

def show_spoilage_risk():

    conn = create_connection()

    if conn:
        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    container_id,
                    AVG(temperature),
                    AVG(humidity)
                FROM Sensor_Readings
                GROUP BY container_id
            """)

            results = cursor.fetchall()

            print("\nSpoilage Risk Analysis")
            print("----------------------")

            for row in results:

                container_id = row[0]
                temperature = row[1]
                humidity = row[2]

                if temperature > 35 or humidity > 85:
                    risk_level = "High"
                    risk_score = 80
                    spoilage_hours = 12

                elif temperature > 30 or humidity > 80:
                    risk_level = "Medium"
                    risk_score = 50
                    spoilage_hours = 36

                else:
                    risk_level = "Low"
                    risk_score = 25
                    spoilage_hours = 72

                analysis_time = datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                cursor.execute("""
                    UPDATE Analytics_Results
                    SET risk_score = ?,
                        risk_level = ?,
                        estimated_spoilage_hours = ?,
                        analysis_timestamp = ?
                    WHERE container_id = ?
                """, (
                    risk_score,
                    risk_level,
                    spoilage_hours,
                    analysis_time,
                    container_id
                ))

                if cursor.rowcount == 0:
                    cursor.execute("""
                        INSERT INTO Analytics_Results
                        (container_id, risk_score, risk_level,
                         estimated_spoilage_hours, analysis_timestamp)
                        VALUES (?, ?, ?, ?, ?)
                    """, (
                        container_id,
                        risk_score,
                        risk_level,
                        spoilage_hours,
                        analysis_time
                    ))

                conn.commit()

                print("Container:", container_id)
                print("Temperature:", temperature)
                print("Humidity:", humidity)
                print("Risk Score:", risk_score)
                print("Risk Level:", risk_level)
                print("Estimated Spoilage Hours:", spoilage_hours)
                print("Risk result saved successfully!")

        except Exception as e:
            print("Spoilage Analysis Error:", e)

        finally:
            conn.close()

if __name__ == "__main__":
    show_sensor_summary()
    show_abnormal_readings()
    show_container_summary()
    show_market_price_comparison()
    show_arbitrage_opportunity()
    show_spoilage_risk()