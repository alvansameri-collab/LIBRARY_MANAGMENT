

class Book:

    def __init__(self, book_id, title, author, category):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.availability = True

    def display_details(self):
        return (
            f"Book ID: {self.book_id}\n"
            f"Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Category: {self.category}\n"
            f"Availability: {'Available' if self.availability else 'Not Available'}"
        )

    def check_availability(self):
        return self.availability

    def borrow_book(self):
        if self.availability:
            self.availability = False
            return True
        return False

    def return_book(self):
        if not self.availability:
            self.availability = True
            return True
        return False
