# Book class to represent each book
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def borrow(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        self.available = True


# Member class for anyone who can borrow books
class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    # Borrow a book
    def borrow_book(self, book):
        if book.borrow():
            self.borrowed_books.append(book)
            print(f"{self.name} borrowed '{book.title}'")
        else:
            print(f"'{book.title}' is not available")

    # Return a book
    def return_book(self, book):
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
            print(f"{self.name} returned '{book.title}'")
        else:
            print(f"{self.name} did not borrow '{book.title}'")

    # List borrowed books
    def list_borrowed_books(self):
        if self.borrowed_books:
            print(f"{self.name} has borrowed:")
            for book in self.borrowed_books:
                print(f" - {book.title}")
        else:
            print(f"{self.name} has no borrowed books")


# Student subclass with borrowing limit
class Student(Member):
    def __init__(self, name, borrow_limit=3):
        super().__init__(name)
        self.borrow_limit = borrow_limit

    def borrow_book(self, book):
        if len(self.borrowed_books) < self.borrow_limit:
            super().borrow_book(book)
        else:
            print(f"{self.name} has reached the borrowing limit of {self.borrow_limit} books")


# Library class to manage collection
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def list_books(self):
        print("Library Books:")
        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print(f" - {book.title} by {book.author} [{status}]")


# Usage Example
lib = Library()

# Add books
lib.add_book(Book("Shirish Ko Phool", "Parijat"))
lib.add_book(Book("Teen Ghumti", "Bisheshwar Prasad Koirala"))
lib.add_book(Book("Summer Love", "Subin Bhattarai"))

# Create student
ajay = Student("Ajay")

# List books
lib.list_books()

# Borrow books
ajay.borrow_book(lib.books[0])
ajay.borrow_book(lib.books[1])
ajay.borrow_book(lib.books[2])
ajay.borrow_book(Book("Extra Book", "Author"))  # Exceeds limit

# List borrowed books
ajay.list_borrowed_books()

# Return book
ajay.return_book(lib.books[0])
ajay.list_borrowed_books()

# Library view
lib.list_books()