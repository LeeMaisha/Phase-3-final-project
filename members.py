import sqlite3
from datetime import datetime

DATABASE_NAME = 'library.db'

def get_db_connection():
    """Returns a connection object to the database."""
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def add_member():
    """Prompts for member details and adds a new member to the database."""
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    email = input("Enter email address: ")

    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO member (first_name, last_name, email_address) VALUES (?, ?, ?)",
                       (first_name, last_name, email))
        conn.commit()
        print(f"Member '{first_name} {last_name}' added successfully!")
    except sqlite3.IntegrityError:
        print(f"Error: A member with email '{email}' already exists.")
    except sqlite3.Error as e:
        print(f"Error adding member: {e}")
    finally:
        conn.close()

def list_members():
    """Retrieves and prints all members from the database."""
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, first_name, last_name, email_address FROM member")
        members = cursor.fetchall()

        if not members:
            print("No members found.")
            return

        print("\n--- All Members ---")
        for member in members:
            print(f"ID: {member['id']}, Name: {member['first_name']} {member['last_name']}, Email: {member['email_address']}")
        print("-------------------\n")
    except sqlite3.Error as e:
        print(f"Error listing members: {e}")
    finally:
        conn.close()

def delete_member():
    """Prompts for a member ID and deletes the corresponding member."""
    member_id = input("Enter the ID of the member to delete: ")
    try:
        member_id = int(member_id)
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM member WHERE id = ?", (member_id,))
        if cursor.rowcount > 0:
            conn.commit()
            print(f"Member with ID {member_id} deleted successfully.")
        else:
            print(f"No member found with ID {member_id}.")
    except sqlite3.Error as e:
        print(f"Error deleting member: {e}")
    finally:
        conn.close()
