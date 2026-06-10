import sqlite3

def create_connection():
    return sqlite3.connect(":memory:")

def create_table(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        )
    """)
    conn.commit()

def insert_users(conn):
    users = [
        (1, "Alice Johnson", "alice@example.com"),
        (2, "Bob Smith", "bob@example.com"),
        (3, "Charlie Brown", "charlie@example.com")
    ]

    cursor = conn.cursor()
    cursor.executemany("INSERT INTO users VALUES (?, ?, ?)", users)
    conn.commit()

def fetch_users(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()

    for row in rows:
        print(row)

def main():
    conn = create_connection()
    create_table(conn)
    insert_users(conn)
    fetch_users(conn)
    conn.close()

if __name__ == "__main__":
    main()