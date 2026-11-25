import sqlite3
import os

# Database file path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

DB_PATH = os.path.join(BASE_DIR, "database", "atmosync.db")


def create_connection():
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.execute("PRAGMA foreign_keys = ON")
        print("Database connected successfully!")
        return conn

    except sqlite3.Error as e:
        print("Database connection error:", e)
        return None


if __name__ == "__main__":
    connection = create_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type = 'table'
        """)

        tables = cursor.fetchall()

        print("\nTables in AtmoSync Database:")

        for table in tables:
            print(table[0])

        cursor.execute("SELECT * FROM Containers")
        print("\nContainer Records:")

        for row in cursor.fetchall():
            print(row)

        cursor.execute("SELECT * FROM Sensor_Readings")
        print("\nSensor Readings:")

        for row in cursor.fetchall():
            print(row)

        connection.close()
        print("\nDatabase connection closed.")