class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        self.books[book.book_id] = book

    def get_book(self, book_id):
        return self.books.get(book_id)

    def remove_book(self, book_id):
        return self.books.pop(book_id, None)

    def issue_book(self, book_id):
        book = self.books.get(book_id)
        if book:
            book.issue()

    def return_book(self, book_id):
        book = self.books.get(book_id)
        if book:
            book.return_book()

    def get_all_books(self):
        return list(self.books.values())

    
