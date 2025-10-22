from book import Book


# Define Member class
class Member:
    # Constructor
    def __init__(self, firstName, lastName, dob, ID):
        self.firstName = firstName
        self.lastName = lastName
        self.dob = dob
        self.ID = ID
        self.currentBooks = []

    def member_info(self):
        return (
            f"{self.firstName} {self.lastName}, born {self.dob}, ID {self.ID}"
            f" Books on loan {self.check_list()}"
        )

    # Return a copy of the currentBooks list
    def check_list(self):
        return ", ".join(book.title for book in self.currentBooks)

    # Check if book is available, add to currentBooks, amend book availability
    def borrow_book(self, book):
        if book.isAvailable:
            self.currentBooks.append(book)
            book.isAvailable = False
            book.borrower = self
            return True
        else: return False

    # Check Member owns book, remove from currentBooks, amend book availability
    def return_book(self, book):
        if book in self.currentBooks:
            self.currentBooks.remove(book)
            book.isAvailable = True
            book.borrower = None
            return True
        else: return False
