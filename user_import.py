import csv
import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE
)
""")

with open("users.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row["name"].strip()
        email = row["email"].strip()

        if name and "@" in email:
            cursor.execute(
                "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                (name, email)
            )

conn.commit()

cursor.execute("SELECT name, email FROM users")
rows = cursor.fetchall()

print(f"\nImported Users ({len(rows)} rows):")
for row in rows:
    print(f"Name: {row[0]} | Email: {row[1]}")

conn.close()