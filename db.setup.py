import sqlite3
from datetime import datetime

DATABASE_NAME = 'library.db'

def create_tables():
    """Establishes a connection to the SQLite database and creates tables."""
    conn = None
    try:
        conn = sqlite3.connect(DATABASE_NAME)
        cursor = conn.cursor()

        # Create member table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS member (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name VARCHAR(255) NOT NULL,
                last_name VARCHAR(255) NOT NULL,
                email_address VARCHAR(255) UNIQUE NOT NULL
            );
        ''')

        # Create books table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title VARCHAR(255) NOT NULL,
                author VARCHAR(255) NOT NULL,
                published_year INTEGER NOT NULL
            );
        ''')

        # Create suggestions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS suggestions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                member_id INTEGER NOT NULL,
                book_id INTEGER NOT NULL,
                suggested_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (member_id) REFERENCES member(id) ON DELETE CASCADE,
                FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE CASCADE
            );
        ''')

        # Create votes table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS votes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                member_id INTEGER NOT NULL,
                suggestions_id INTEGER NOT NULL,
                voted_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (member_id) REFERENCES member(id) ON DELETE CASCADE,
                FOREIGN KEY (suggestions_id) REFERENCES suggestions(id) ON DELETE CASCADE,
                UNIQUE (member_id, suggestions_id) -- A member can only vote once per suggestion
            );
        ''')

        conn.commit()
        print(f"Database '{DATABASE_NAME}' and tables created successfully.")

    except sqlite3.Error as e:
        print(f"Error creating tables: {e}")
    finally:
        if conn:
            conn.close()

def seed_data():
    """Inserts sample data into the tables."""
    conn = None
    try:
        conn = sqlite3.connect(DATABASE_NAME)
        cursor = conn.cursor()

        # Seed Members
        members = [
            ('Alice', 'Smith', 'alice.smith@example.com'),
            ('Bob', 'Johnson', 'bob.j@example.com'),
            ('Charlie', 'Brown', 'charlie.b@example.com')
        ]
        cursor.executemany("INSERT OR IGNORE INTO member (first_name, last_name, email_address) VALUES (?, ?, ?)", members)

        # Seed Books
        books = [
            ('The Great Gatsby', 'F. Scott Fitzgerald', 1925),
            ('1984', 'George Orwell', 1949),
            ('To Kill a Mockingbird', 'Harper Lee', 1960),
            ('Pride and Prejudice', 'Jane Austen', 1813)
        ]
        cursor.executemany("INSERT OR IGNORE INTO books (title, author, published_year) VALUES (?, ?, ?)", books)

        conn.commit()
        print("Sample data seeded successfully.")

        # Seed Suggestions (requires existing member and book IDs)
        # Assuming member IDs 1, 2, 3 and book IDs 1, 2, 3, 4
        # We need to fetch the actual IDs if they are not fixed or if 'OR IGNORE' skipped some
        alice_id = cursor.execute("SELECT id FROM member WHERE email_address = 'alice.smith@example.com'").fetchone()[0]
        bob_id = cursor.execute("SELECT id FROM member WHERE email_address = 'bob.j@example.com'").fetchone()[0]
        charlie_id = cursor.execute("SELECT id FROM member WHERE email_address = 'charlie.b@example.com'").fetchone()[0]

        gatsby_id = cursor.execute("SELECT id FROM books WHERE title = 'The Great Gatsby'").fetchone()[0]
        nineteen84_id = cursor.execute("SELECT id FROM books WHERE title = '1984'").fetchone()[0]
        mockingbird_id = cursor.execute("SELECT id FROM books WHERE title = 'To Kill a Mockingbird'").fetchone()[0]
        pride_id = cursor.execute("SELECT id FROM books WHERE title = 'Pride and Prejudice'").fetchone()[0]


        suggestions = [
            (alice_id, gatsby_id, datetime.now()),
            (bob_id, nineteen84_id, datetime.now()),
            (charlie_id, mockingbird_id, datetime.now())
        ]
        cursor.executemany("INSERT INTO suggestions (member_id, book_id, suggested_at) VALUES (?, ?, ?)", suggestions)
        conn.commit()
        print("Sample suggestions seeded successfully.")

        # Seed Votes (requires existing member and suggestion IDs)
        suggestion1_id = cursor.execute("SELECT id FROM suggestions WHERE member_id = ? AND book_id = ?", (alice_id, gatsby_id)).fetchone()[0]
        suggestion2_id = cursor.execute("SELECT id FROM suggestions WHERE member_id = ? AND book_id = ?", (bob_id, nineteen84_id)).fetchone()[0]

        votes = [
            (bob_id, suggestion1_id, datetime.now()), # Bob votes for Alice's suggestion
            (alice_id, suggestion2_id, datetime.now()) # Alice votes for Bob's suggestion
        ]
        cursor.executemany("INSERT OR IGNORE INTO votes (member_id, suggestions_id, voted_at) VALUES (?, ?, ?)", votes)
        conn.commit()
        print("Sample votes seeded successfully.")

    except sqlite3.Error as e:
        print(f"Error seeding data: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    create_tables()
    seed_data()
