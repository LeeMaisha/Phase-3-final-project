import sqlite3

def init_db():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

 
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS member (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS book (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        year INTEGER
    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS suggestion (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        suggested_by INTEGER,
        FOREIGN KEY (suggested_by) REFERENCES member(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vote (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        member_id INTEGER,
        suggestion_id INTEGER,
        UNIQUE(member_id, suggestion_id),
        FOREIGN KEY (member_id) REFERENCES member(id),
        FOREIGN KEY (suggestion_id) REFERENCES suggestion(id)
    )
    """)

    conn.commit()
    conn.close()

def add_member(first_name, last_name, email):
    try:
        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO member (first_name, last_name, email) VALUES (?, ?, ?)",
                       (first_name, last_name, email))
        conn.commit()
        print(" Member added successfully")
    except sqlite3.Error as e:
        print(" Error adding member:", e)
    finally:
        conn.close()


def list_members():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM member")
    rows = cursor.fetchall()
    print("\n--- Members ---")
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} {row[2]} | Email: {row[3]}")
    conn.close()

def add_book(title, author, year):
    try:
        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO book (title, author, year) VALUES (?, ?, ?)",
                       (title, author, year))
        conn.commit()
        print("Book added successfully")
    except sqlite3.Error as e:
        print("Error adding book:", e)
    finally:
        conn.close()


def list_books():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM book")
    rows = cursor.fetchall()
    print("\n--- Books ---")
    for row in rows:
        print(f"ID: {row[0]} | Title: {row[1]} | Author: {row[2]} | Year: {row[3]}")
    conn.close()

def add_suggestion(title, author, member_id):
    try:
        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO suggestion (title, author, suggested_by) VALUES (?, ?, ?)",
                       (title, author, member_id))
        conn.commit()
        print("suggestion added successfully")
    except sqlite3.Error as e:
        print("Error adding suggestion:", e)
    finally:
        conn.close()


def list_suggestions():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    cursor.execute

    rows = cursor.fetchall()
    print("\n--- Suggestions ---")
    for row in rows:
        print(f"ID: {row[0]} | Title: {row[1]} | Author: {row[2]} | Suggested by: {row[3]} | Votes: {row[4]}")
    conn.close()


def add_vote(member_id, suggestion_id):
    try:
        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO vote (member_id, suggestion_id) VALUES (?, ?)",
                       (member_id, suggestion_id))
        conn.commit()
        print("Vote added successfully")
    except sqlite3.IntegrityError:
        print(" You already voted for this suggestion!")
    except sqlite3.Error as e:
        print(" Error voting:", e)
    finally:
        conn.close()


def main():
    init_db()

    while True:
        print("\n--- Library Management System ---")
        print("1. Add Member")
        print("2. List Members")
        print("3. Add Book")
        print("4. List Books")
        print("5. Add Suggestion")
        print("6. List Suggestions")
        print("7. Vote for Suggestion")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            first = input("Enter first name: ")
            last = input("Enter last name: ")
            email = input("Enter email address: ")
            add_member(first, last, email)

        elif choice == "2":
            list_members()

        elif choice == "3":
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            year = input("Enter year published: ")
            add_book(title, author, year)

        elif choice == "4":
            list_books()

        elif choice == "5":
            title = input("Enter suggestion title: ")
            author = input("Enter suggestion author: ")
            member_id = input("Enter your member ID: ")
            add_suggestion(title, author, member_id)

        elif choice == "6":
            list_suggestions()

        elif choice == "7":
            member_id = input("Enter your member ID: ")
            suggestion_id = input("Enter suggestion ID to vote for: ")
            add_vote(member_id, suggestion_id)

        elif choice == "8":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()