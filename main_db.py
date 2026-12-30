from db import (
get_connection,
init_db,
add_author,
add_book,
get_books_with_authors,
get_total_pages,
get_books_by_country,
)


if __name__ == '__main__':
    conn = get_connection()
    try:
        init_db(conn)

        author1 = add_author(conn, "Лев Николаевич Толстой", "Россия")
        author2 = add_author(conn, "Виктор Гюго", "Франция")

        add_book(conn, "Война и мир", 1225, author1)
        add_book(conn, "Анна Каренина", 864, author1)
        add_book(conn, "Отверженные", 1462, author2)

        print("Книги с авторами:")
        for title, name, country, pages in get_books_with_authors(conn):
            print(f"{title} | {name} | {country} | {pages}")

        print(f"\nВсего страниц: {get_total_pages(conn)}")

        print("Книги по странам:")
        for country, count in get_books_by_country(conn):
            print(f"{country}: {count}")
    finally:
        conn.close()