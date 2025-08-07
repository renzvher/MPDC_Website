import sqlite3
from datetime import datetime

conn = sqlite3.connect("database/mpdc.db")
cursor = conn.cursor()

# Create table for land records
cursor.execute("""
    CREATE TABLE IF NOT EXISTS lands (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title_no TEXT,
        lot_no TEXT,
        owner_name TEXT,
        location TEXT,
        land_area TEXT,
        zoning_type TEXT
    )
""")

# Create table for users
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL
    )
""")

# Insert default admin if not exists
cursor.execute("SELECT * FROM users WHERE username = ?", ("admin",))
if cursor.fetchone() is None:
    cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", ("admin", "admin", "admin"))

# ✅ Create activity log table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS activity_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        action TEXT NOT NULL,
        timestamp TEXT NOT NULL
    )
""")

# Check if table exists
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='activity_log';")
table = cursor.fetchone()

if table:
    print("✅ 'activity_log' table exists.")
    # Show structure
    cursor.execute("PRAGMA table_info(activity_log);")
    columns = cursor.fetchall()
    for col in columns:
        print(f"Column: {col[1]}, Type: {col[2]}")
else:
    print("❌ 'activity_log' table does NOT exist.")

conn.close()

conn.commit()
conn.close()
print("✅ Database initialized with tables and default admin user.")