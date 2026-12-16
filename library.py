from book import Book
import csv
from pathlib import Path

from datetime import date, timedelta
from loan import Loan


class Library:

    DATA_FOLDER = Path(__file__).parent / "data"
    BOOKS_FILE = DATA_FOLDER / "books.csv"

    def save_books(self):

        self.DATA_FOLDER.mkdir(exist_ok=True)

        with open(self.BOOKS_FILE, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "book_id", "title", "author",
                "category", "availability"
            ])

            for book in self.books.values():
                writer.writerow([
                    book.book_id,
                    book.title,
                    book.author,
                    book.category,
                    book.availability
                ])

        print("Books saved successfully.")

    
    def save_members(self):

        with open(self.DATA_FOLDER / "members.csv", "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(["member_id", "name", "email", "phone"])

            for member in self.members.values():
                writer.writerow([
                    member.member_id,
                    member.name,
                    member.email,
                    member.phone
                ])

        print("Members saved successfully.")


    def save_loans(self):

        with open(self.DATA_FOLDER / "loans.csv", "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "loan_id", "book_id", "member_id",
                "loan_date", "due_date", "return_date"
            ])

            for loan in self.loans:
                writer.writerow([
                    loan.loan_id,
                    loan.book.book_id,
                    loan.member.member_id,
                    loan.loan_date,
                    loan.due_date,
                    loan.return_date
                ])

        print("Loans saved successfully.")

    def load_books(self):

        if not self.BOOKS_FILE.exists():
            return

        with open(self.BOOKS_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                book = Book(
                    row["book_id"],
                    row["title"],
                    row["author"],
                    row["category"]
                )

                book.availability = row["availability"].lower() == "true"
                self.books[book.book_id] = book

        print("Books loaded successfully.")


    def __init__(self):
        self.books = {}
        self.members = {}
        self.loans = []

    def add_book(self, book):
        self.books[book.book_id] = book
        return "Book added successfully."

    def add_member(self, member):
        self.members[member.member_id] = member
        return True

    def display_books(self):
        details = []
        for book in self.books.values():
            details.append(book.display_details())

        return "\n----------------\n".join(details)

    def display_members(self):
        details = []
        for member in self.members.values():
            details.append(member.display_details())

        return "\n----------------\n".join(details)

    def borrow_book(self, book_id, member_id):

        book = self.books.get(book_id, None)
        member = self.members.get(member_id, None)

        if book is None:
            return "Book not found."

        if member is None:
            return "Member not found."
        if not book.check_availability():
            return "This book is already borrowed."

        book.borrow_book()
        member.borrow_book(book)

        today = date.today()
        due = today + timedelta(days=14)

        loan_id = f"L{len(self.loans) + 1:03d}"

        loan = Loan(
            loan_id,
            book,
            member,
            today.isoformat(),
            due.isoformat()
        )

        self.loans.append(loan)
        self.save_loans()

        return f"{book.title} borrowed successfully. Due date: {due}"
    
    def return_book(self, book_id, member_id):

        for loan in self.loans:

            if (loan.book.book_id == book_id
                    and loan.member.member_id == member_id
                    and loan.return_date is None):

                loan.book.return_book()
                loan.member.return_book(loan.book)
                loan.complete_return(date.today().isoformat())
                self.save_loans()
                
                return "Book returned successfully."

        return "No active loan found."


    def search_book(self, search):

        book = self.books.get(search)

        if book is None:
            for b in self.books.values():
                if b.title.lower() == search.lower():
                    book = b
                    break

        if book is None:
            return "Book not found."

        if book.check_availability():
            status = "Available"
            borrower = "Nobody. The book is available."
        else:
            status = "Borrowed"
            borrower = "Not found"

            for loan in self.loans:
                if loan.book.book_id == book.book_id and loan.return_date is None:
                    borrower = loan.member.name
                    break

        return (
            f"Title: {book.title}\n"
            f"Author: {book.author}\n"
            f"Status: {status}\n"
            f"Borrowed by: {borrower}"
        )


    def search_member(self, search):

        member = self.members.get(search)

        if member is None:
            for m in self.members.values():
                if m.name.lower() == search.lower():
                    member = m
                    break

        if member is None:
            return "Member not found."

        details = [
            f"Member: {member.name}",
            f"Member ID: {member.member_id}",
            f"Email: {member.email}",
            "Books currently borrowed:"
        ]

        found = False

        for loan in self.loans:
            if (loan.member.member_id == member.member_id
                    and loan.return_date is None):

                details.append(loan.book.title)
                found = True

        if not found:
            details.append("No books currently borrowed.")

        return "\n".join(details)
