from pathlib import Path
from datetime import datetime
from models import Author, Book
from collections import Counter

def read_books(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            title, author_name, country, pages = line.strip().split("|")
            yield Book(title, Author(author_name, country), int(pages))

if __name__ == "__main__":
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True, parents=True)

    books_file = data_dir / "books.txt"
    log_file = data_dir / "log.txt"

    books = list(read_books(books_file))
    rate_countrys = Counter(book.author.country for book in books)
    total_pages = sum(len(book) for book in books)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"{timestamp} — обработано книг: {len(books)}, всего страниц: {total_pages}\n"
    if rate_countrys:
        top_country, top_count = rate_countrys.most_common(1)[0]
        log_line += f"Самая популярная страна: {top_country}, встречается {top_count} раз\n"

    with open(log_file, "a", encoding="utf-8") as f:
        f.write(log_line)
    print(f"Готово. Записано в {log_file}")
#Статистика по странам
    print(f"Статистика по странам:")
    for country, rate in rate_countrys.most_common():
        print(f"{country}: {rate}")