class Book:
    def __init__(self,book_id,title,author,available=True):
        self.book_id =book_id
        self.title=title
        self.author=author
        self.available=available
def issue(self):
 if  self.available:
     self.available=False
     print("Book issued Sucessfully ")
 else:
        print("already successfully")   

def return_book(self):
    if not self .avaiable:
        self.available=True 
        print("Book returned sucessfully ")
    else:
        print("Book is already available")
def to_dict(self):
    return{
        "book_id":self.book_id,
        "title":self.title,
        "author":self.author,
    }

@classmethod

def from_dict(cls,data):
    return cls(
        data["book_id"],
        data["title"],
        data["available"]
    )
     
    



