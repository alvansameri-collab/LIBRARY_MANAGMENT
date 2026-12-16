from datetime import date, timedelta



class Member:

    def __init__(self, member_id, name, email, phone):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.phone = phone
        self.borrowed_books = []

    def display_details(self):
        return (
            f"Member ID: {self.member_id}\n"
            f"Name: {self.name}\n"
            f"Email: {self.email}\n"
            f"Phone: {self.phone}"
        )

    def borrow_book(self, book):
        self.borrowed_books.append(book)
        return f"{book.title} has been borrowed."

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            return f"{book.title} has been returned."
        return "This book was not borrowed by this member."

    def check_borrowed_books(self):
        return self.borrowed_books