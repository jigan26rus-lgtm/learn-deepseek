from fastapi import FastAPI, HTTPException
from db import get_connection, get_books_with_authors, get_total_pages, get_books_by_country, add_book
from pydantic import BaseModel

app = FastAPI(title="Book Catalog API")

class BookCreate(BaseModel):
    title: str
    pages: int
    author_id: int

@app.post("/books", status_code=201)
def create_book(book: BookCreate):
    conn = get_connection()
    try:
        add_book(conn, book.title, book.pages, book.author_id)
    finally:
        conn.close()
    return {"status": "book created", "title": book.title}

@app.get("/books")
def list_books():
    conn = get_connection()
    try:
        rows = get_books_with_authors(conn)
    finally:
        conn.close()
    return [
        {"title":title, "author":name, "country": country, "pages": pages}
        for title, name, country, pages in rows
    ]

@app.get("/books/{book_id}")
def get_book(book_id: int):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT b.id, b.title, a.name, a.country, b.pages "
            "FROM books b JOIN authors a ON b.author_id = a.id "
            "WHERE b.id = ?",
            (book_id,)
        ).fetchone()
    finally:
        conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"id": row[0], "title": row[1], "author": row[2], "country": row[3], "pages": row[4]}

@app.get("/stats")
def stats():
    conn = get_connection()
    try:
        total_books = len(get_books_with_authors(conn))
        total_pages = get_total_pages(conn)
        by_country = get_books_bАy_country(conn)
    finally:
        conn.close()
    return {
        "total_books": total_books,
        "total_pages": total_pages,
        "by_country": [{"country": c, "count": n} for c, n in by_country],
    }