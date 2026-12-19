import requests
import sqlite3

url = "https://openlibrary.org/subjects/python.json?limit=5"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
except Exception as e:
    print("Error fetching API data:", e)
    exit()

conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER,
    UNIQUE(title, author)
)
""")

for book in data.get("works", []):
    title = book.get("title", "Unknown")
    authors = book.get("authors", [])
    author = authors[0].get("name", "Unknown") if authors else "Unknown"
    year = book.get("first_publish_year")

    cursor.execute(
        "INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        (title, author, year)
    )

conn.commit()

cursor.execute("SELECT title, author, publication_year FROM books")
rows = cursor.fetchall()

print(f"\nSaved Books ({len(rows)} rows):")
for row in rows:
    print(f"Title: {row[0]} | Author: {row[1]} | Year: {row[2]}")

conn.close()