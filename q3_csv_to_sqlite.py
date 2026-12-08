"""Q3: Import users (name, email) from a CSV into SQLite with validation and dedup."""
import csv
import re
import sqlite3
import sys

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def import_csv(csv_path, db_path="users.db"):
    conn = sqlite3.connect(db_path)
    conn.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE)""")
    inserted = skipped = 0
    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            name, email = (row.get("name") or "").strip(), (row.get("email") or "").strip().lower()
            if not name or not EMAIL_RE.match(email):
                skipped += 1
                continue
            cur = conn.execute("INSERT OR IGNORE INTO users (name, email) VALUES (?,?)", (name, email))
            inserted += cur.rowcount
            skipped += 1 - cur.rowcount
    conn.commit()
    print(f"Inserted: {inserted} | Skipped (invalid/duplicate): {skipped}")
    for r in conn.execute("SELECT id, name, email FROM users"):
        print(r)
    conn.close()

if __name__ == "__main__":
    import_csv(sys.argv[1] if len(sys.argv) > 1 else "users.csv")
