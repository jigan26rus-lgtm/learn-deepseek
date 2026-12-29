from .author import Author

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r}, {self.pages!r})"

    def __str__(self):
        return f"{self.title} - {self.author.name}, {self.pages} стр."

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        if not isinstance(self.author, Author):
            return False
        return (self.title == other.title) and (self.author == other.author)

    def __len__(self):
        return self.pages