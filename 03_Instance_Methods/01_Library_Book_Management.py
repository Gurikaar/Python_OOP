class LibraryBook:

    def __init__(self, book_name, author):
        self.book_name = book_name
        self.author = author
        self.is_available = True

    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            print("Book borrowed successfully")
        else:
            print("Book is already borrowed")

    def return_book(self):
        if not self.is_available:
            self.is_available = True
            print("Book returned successfully")
        else:
            print("Book is already available")

    def display_status(self):
        print(f"Book: {self.book_name}")
        print(f"Author: {self.author}")

        if self.is_available:
            print("Status: Available")
        else:
            print("Status: Borrowed")


book1 = LibraryBook("Python Basics", "John")

book1.display_status()

book1.borrow_book()
book1.display_status()

book1.borrow_book()

book1.return_book()
book1.display_status()