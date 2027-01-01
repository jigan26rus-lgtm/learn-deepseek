from fastapi.testclient import TestClient
from api import app

client = TestClient(app)

def test_list_books():
    response = client.get("/books")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_book_not_found():
    response = client.get("/books/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Book not found"

def test_stats():
    response = client.get("/stats")
    assert response.status_code == 200
    data = response.json()
    assert "total_pages" in data
    assert"total_books" in data
    assert "by_country" in data

def test_create_book_validation_error():
    response = client.post("/books", json={"title": "test", "pages": "abc", "author_id": 1})
    assert response.status_code == 422

def test_delette_not_found():
    response = client.delete("/books/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Book not found"

def test_create_and_delete_book():
    #Создаем книгу
    response = client.post("/books", json={"title": "Тестовая книга",
                                           "pages": 100, "author_id": 1})
    assert response.status_code == 201
    #Находим созданную книгу в списке
    books = client.get("/books").json()
    created = next(b for b in books if b["title"] == "Тестовая книга")
    book_id = created["id"]

    #Удаляем книгу
    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 204

    #Проверяем, что книга удалена
    response = client.get(f"/books/{book_id}")
    assert response.status_code == 404