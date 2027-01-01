from fastapi import FastAPI, HTTPException
from db import get_connection, get_books_with_authors, get_total_pages, get_books_by_country, add_book
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Book Catalog API")

class BookCreate(BaseModel):
    title: str
    pages: int
    author_id: int

class BookUpdate(BaseModel):
    title: Optional[str] = None
    pages: Optional[int] = None
    author_id: Optional[int] = None

@app.put("/books/{book_id}")
def update_book(book_id: int, book: BookUpdate):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT id FROM books WHERE id = %s", (book_id,))
        if cur.fetchone() is None:
            raise HTTPException(status_code=404, detail="Book not found")

        #Собираем только присланные поля
        fields = []
        values = []
        if book.title is not None:
            fields.append("title = %s")
            values.append(book.title)
        if book.pages is not None:
            fields.append("pages = %s")
            values.append(book.pages)
        if book.author_id is not None:
            fields.append("author_id = %s")
            values.append(book.author_id)

        if not fields:
            raise HTTPException(status_code=400, detail="No fields to update")

        values.append(book_id)
        with conn:
            cur.execute(
                f"UPDATE books SET {', '.join(fields)} WHERE id = %s",
                values
            )
    finally:
        conn.close()

    return {"status": "updated", "book_id": book_id}

@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):
    conn = get_connection()
    try:
        with conn:
            cur = conn.cursor()
            cur.execute(
                "DELETE FROM books WHERE id = %s", (book_id,)
            )
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Book not found")
    finally:
        conn.close()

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
        {"id":book_id, "title":title, "author":name, "country": country, "pages": pages}
        for book_id, title, name, country, pages in rows
    ]

@app.get("/books/{book_id}")
def get_book(book_id: int):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "SELECT b.id, b.title, a.name, a.country, b.pages "
            "FROM books b JOIN authors a ON b.author_id = a.id "
            "WHERE b.id = %s",
            (book_id,)
        )
        row = cur.fetchone()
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
        by_country = get_books_by_country(conn)
    finally:
        conn.close()
    return {
        "total_books": total_books,
        "total_pages": total_pages,
        "by_country": [{"country": c, "count": n} for c, n in by_country],
    }