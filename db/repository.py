import sqlite3
from db.schema import CREATE_AUTHORS_TABLE, CREATE_BOOKS_TABLE

DB_PATH = "data/catalog.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db(conn):
    with conn:
        conn.execute(CREATE_AUTHORS_TABLE)
        conn.execute(CREATE_BOOKS_TABLE)

def add_author(conn, name, country):
    with conn:
        cur = conn.execute("INSERT INTO authors (name, country) VALUES (?, ?)", (name, country))
        return cur.lastrowid

def add_book(conn, title, pages, author_id):
    with conn:
        conn.execute("INSERT INTO books (title, pages, author_id) VALUES (?, ?, ?)", (title, pages, author_id))


def get_books_with_authors(conn):
    cur = conn.execute("""SELECT b.title, a.name, a.country, b.pages 
    FROM books b JOIN authors a ON b.author_id = a.id""")
    return cur.fetchall()

def get_total_pages(conn):
    cur = conn.execute("""SELECT SUM(pages) FROM books""")
    return cur.fetchone()[0] or 0

def get_books_by_country(conn):
    cur = conn.execute("""SELECT a.country, COUNT(*) AS cnt 
    FROM books b join authors a ON b.author_id = a.id
    GROUP BY a.country
    ORDER BY cnt DESC""")
    return cur.fetchall()