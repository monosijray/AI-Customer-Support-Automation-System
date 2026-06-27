import sqlite3


# Connect to database
conn = sqlite3.connect("memory.db")
cursor = conn.cursor()


# Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    query TEXT
)
""")

conn.commit()


# Save customer interaction
def save_memory(customer_name, query):

    cursor.execute(
        """
        INSERT INTO history(customer_name, query)
        VALUES (?, ?)
        """,
        (customer_name, query)
    )

    conn.commit()


# Recall previous interaction
def recall_memory(customer_name):

    cursor.execute(
        """
        SELECT query
        FROM history
        WHERE customer_name = ?
        ORDER BY id DESC
        LIMIT 1
        """,
        (customer_name,)
    )

    row = cursor.fetchone()

    if row:
        return row[0]

    return "No previous issue found."


# Close database connection
def close_connection():
    conn.close()