"""
Quick DB migration script to add the 'weight' column to the product table.
Safe to run multiple times – skips if column already exists.
"""
import sqlite3
import os

basedir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(basedir, 'royal_cakes.db')

print(f"Connecting to: {db_path}")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Check if 'weight' column already exists
cursor.execute("PRAGMA table_info(product)")
columns = [row[1] for row in cursor.fetchall()]
print(f"Existing columns: {columns}")

if 'weight' not in columns:
    print("Adding 'weight' column...")
    cursor.execute("ALTER TABLE product ADD COLUMN weight VARCHAR(50) DEFAULT '1/2kg'")
    conn.commit()
    print("✅ 'weight' column added successfully!")
else:
    print("✅ 'weight' column already exists, skipping.")

# Verify migration
cursor.execute("SELECT COUNT(*) FROM product")
count = cursor.fetchone()[0]
print(f"✅ Total products in DB: {count}")

conn.close()
print("Migration complete!")
