import sqlite3
import os

os.makedirs("data/db", exist_ok=True)

conn = sqlite3.connect("data/db/bluestock_mf.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS mutual_funds (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scheme_name TEXT,
    nav REAL,
    date TEXT
)
""")

conn.commit()

print("Table created successfully!")

conn.close()