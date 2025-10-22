class Book:
    def __init__(self, title, author, year, isAvailable, borrower):
        self.title = title
        self.author = author
        self.year = year
        self.isAvailable = isAvailable
        self.borrower = borrower

    def show_info(self):
        return (
            f"{self.title} by {self.author} ({self.year}) - "
            f"{'Available' if self.isAvailable else 'Checked out'}"
        )

    def check_availability(self):
        return self.isAvailable

    def borrow_book(self):
        if self.isAvailable:
            print("You borrow the book.")
            self.isAvailable = False
        else:
            print("Sorry, the book is already checked out.")

    def return_book(self):
        if not self.isAvailable:
            print("You return the book")
            self.isAvailable = True
        else:
            print("Sorry, the book has already been returned.")
