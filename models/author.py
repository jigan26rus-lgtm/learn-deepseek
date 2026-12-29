class Author:
    def __init__(self, name, country):
        self.name = name
        self.country = country

    def __eq__(self, other):
        if not isinstance(other, Author):
            return NotImplemented
        return (self.name == other.name) and (self.country == other.country)

    def __repr__(self):
        return f"Author({self.name!r}, {self.country!r})"

    def __str__(self):
        return f"Author: {self.name}, {self.country}"