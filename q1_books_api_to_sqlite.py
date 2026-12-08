"""Q1: Fetch books from a REST API, store in SQLite, display them.
API used: Open Library search (https://openlibrary.org/search.json). Falls back to
sample data if the network is unavailable so the script always runs."""
import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json"
DB_FILE = "books.db"

SAMPLE = [
    {"title": "Clean Code", "author_name": ["Robert C. Martin"], "first_publish_year": 2008},
    {"title": "The Pragmatic Programmer", "author_name": ["Andrew Hunt"], "first_publish_year": 1999},
    {"title": "Fluent Python", "author_name": ["Luciano Ramalho"], "first_publish_year": 2015},
]

def fetch_books(query="python programming", limit=20):
    try:
        r = requests.get(API_URL, params={"q": query, "limit": limit,
                         "fields": "title,author_name,first_publish_year"}, timeout=10)
        r.raise_for_status()
        return r.json().get("docs", [])
    except requests.RequestException as e:
        print(f"[warn] API unavailable ({e}); using sample data")
        return SAMPLE

def init_db(conn):
    conn.execute("""CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT,
        publication_year INTEGER,
        UNIQUE(title, author))""")

def store_books(conn, docs):
    rows = [(d.get("title"), ", ".join(d.get("author_name", ["Unknown"])),
             d.get("first_publish_year")) for d in docs if d.get("title")]
    conn.executemany("INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?,?,?)", rows)
    conn.commit()

def display_books(conn):
    print(f"{'ID':<4}{'Title':<45}{'Author':<30}{'Year':<6}")
    print("-" * 85)
    for i, t, a, y in conn.execute("SELECT id, title, author, publication_year FROM books ORDER BY publication_year"):
        print(f"{i:<4}{t[:43]:<45}{(a or '')[:28]:<30}{y or 'N/A':<6}")

if __name__ == "__main__":
    with sqlite3.connect(DB_FILE) as conn:
        init_db(conn)
        store_books(conn, fetch_books())
        display_books(conn)
