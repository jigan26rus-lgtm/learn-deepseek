import psycopg2
from db.schema import CREATE_AUTHORS_TABLE, CREATE_BOOKS_TABLE

def get_connection():
    return psycopg2.connect(
        host="localhost",
        port=5432,
        dbname="catalog_db",
        user="catalog_user",
        password="catalog_pass"
    )

def init_db(conn):
    with conn:
        cur = conn.cursor()
        cur.execute(CREATE_AUTHORS_TABLE)
        cur.execute(CREATE_BOOKS_TABLE)

def add_author(conn, name, country):
    with (conn):
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO authors (name, country) VALUES (%s, %s) RETURNING id",
            (name, country))
        return cur.fetchone()[0]

def add_book(conn, title, pages, author_id):
    with conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO books (title, pages, author_id) VALUES (%s, %s, %s)"
                     , (title, pages, author_id)
                    )


def get_books_with_authors(conn):
    cur = conn.cursor()
    cur.execute("""
    SELECT b.id, b.title, a.name, a.country, b.pages 
    FROM books b JOIN authors a ON b.author_id = a.id
    """)
    return cur.fetchall()

def get_total_pages(conn):
    cur = conn.cursor()
    cur.execute("SELECT SUM(pages) FROM books")
    return cur.fetchone()[0] or 0

def get_books_by_country(conn):
    cur = conn.cursor()
    cur.execute("""
        SELECT a.country, COUNT(*) AS cnt 
        FROM books b 
        JOIN authors a ON b.author_id = a.id
        GROUP BY a.country
        ORDER BY cnt DESC
    """)
    return cur.fetchall()