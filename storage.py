import json
from book import Book
from library import Library


class Storage:
    def __init__(self, file_path):
        self.file_path = file_path

    def save(self, library):
        data = self.library_to_dict(library)
        with open(self.file_path, "w") as file:
            json.dump(data, file, indent=4)

    def load(self):
        try:
            with open(self.file_path, "r") as file:
                data = json.load(file)
                return self.dict_to_library(data)
        except FileNotFoundError:
            return Library()

    def book_to_dict(self, book):
        return {
            "book_id": book.book_id,
            "title": book.title,
            "author": book.author,
            "available": book.available
        }

    def dict_to_book(self, data):
        return Book(
            data["book_id"],
            data["title"],
            data["author"],
            data["available"]
        )

    def library_to_dict(self, library):
        books_list = []
        for book in library.get_all_books():
            books_list.append(self.book_to_dict(book))
        return {"books": books_list}

    def dict_to_library(self, data):
        library = Library()
        for book_data in data.get("books", []):
            book = self.dict_to_book(book_data)
            library.add_book(book)
        return library