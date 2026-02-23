from library import Library
from storage import Storage
from book import Book

storage = Storage("library_data.json")

library = storage.load()

book1 = Book("B003", "Machine Learning", "Andrew Ng")
library.add_book(book1)

storage.save(library)

print("Book added successfully")