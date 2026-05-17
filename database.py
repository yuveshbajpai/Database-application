import sqlite3

DATABASE_FILE = "students.db"

def get_db_connection():
    connection= sqlite3.connect(DATABASE_FILE)
    connection.row_factory=sqlite3.Row
    return connection