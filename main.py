from library import Library
from storage import Storage
from book import Book

storage = Storage("library_data.json")

library = storage.load()

while True:
    print("\nlibrary menu")
    print("1. Add book")
    print("2. Issue book")
    print("Return book")
    print("4 show all books")
    print(" 5. save and exit")

    choice = input("Enter choice: ")

    if choice == "1":
        book_id=input(" Enter book ID:")
        if library.get_book(book_id) is not None:
         print("BOOK id already exists....")
        else:
          title=input("Enter Title")
        author=input("Enter a author:")
         
        book=Book(book_id,title,author)
        library.add_book(book)
        print("book added succeafully :")
         

    elif choice == "2":
        book_id=input("Enter Book Id to issue")
        book=library.get_book(book_id)
        if book is None:
           print("Book not found")
        elif book.available is False:
           print("book already issued.....")
        else:
           book.issue()
           print("Book issused successfully ")
    elif choice == "3":
       book_id=input(" enter a book_id to return. a book back ")
       book=library.get_book(book_id)
       if book is None:
          print("Book not found")
       elif book.available is True:
          print("Book is already available")
        
       else:
        book.return_book()
        print("Book issued sucessfully.........")
          
          
        

    elif choice == "4":
        books=library.get_all_books()
        if not books:  
           print(" No books in library..")
        else:
           for book in books:
              status="Available " if book.available else "Issued"
              print(f"{book.book_id} | {book.title} | {book.author} | {status}")

    
    elif choice == "5":
        storage.save(library)
        print("Saved.....")
        break
    else:
        print("Invalid choice")

 
