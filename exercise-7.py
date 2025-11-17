class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, library, book_title):
        for book in library.books:
            if book.title == book_title:
                if not book.is_borrowed:
                    book.is_borrowed = True
                    self.borrowed_books.append(book)
                    print(f"{self.name} borrowed '{book.title}'")
                    return
                else:
                    print(f"sorry, '{book.title}' is already borrowed")
                    return
        print(f"sorry, book '{book_title}' not found in library")

    def return_book(self, book_title):
        for book in self.borrowed_books:
            if book.title == book_title:
                book.is_borrowed = False
                self.borrowed_books.remove(book)
                print(f"{self.name} returned '{book.title}'")
                return
        print(f"{self.name} did not borrow '{book_title}'")

class Librarian:
    def __init__(self, name):
        self.name = name

    def add_book(self, library, title, author):
        library.books.append(Book(title, author))
        print(f"{self.name} added '{title}'")

    def remove_book(self, library, title):
        for book in library.books:
            if book.title == title:
                library.books.remove(book)
                print(f"{self.name} removed '{title}'")
                return
        print(f"book '{title}' not found")
class Library:
    def __init__(self):
        self.books = []

    def display_available_books(self):
        print("available books:")
        for book in self.books:
            if not book.is_borrowed:
                print(f"- {book.title} by {book.author}")

library = Library()
librarian = Librarian("Karim")
member1 = Member("Houcine")

librarian.add_book(library, "1984", "George Orwell")
librarian.add_book(library, "Python 101", "Michael Driscoll")

member1.borrow_book(library, "1984")
member1.borrow_book(library, "Python 101")

library.display_available_books()

member1.return_book("1984")
library.display_available_books()

librarian.remove_book(library, "Python 101")
library.display_available_books()
