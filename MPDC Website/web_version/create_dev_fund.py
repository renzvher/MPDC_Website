import sqlite3

# Always use the full path to match your Flask app
conn = sqlite3.connect('C:/MPDC Website/web_version/database.db')
cursor = conn.cursor()

# Create table and insert data
cursor.execute('''
CREATE TABLE IF NOT EXISTS development_fund (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_name TEXT NOT NULL,
    amount REAL NOT NULL,
    year INTEGER NOT NULL,
    remarks TEXT
)
''')

cursor.execute('''
INSERT INTO development_fund (project_name, amount, year, remarks)
VALUES 
('Road Construction', 1200000.00, 2024, 'Ongoing'),
('Health Center Renovation', 800000.00, 2023, 'Completed')
''')

conn.commit()
conn.close()

print("✅ Table created inside correct database.")