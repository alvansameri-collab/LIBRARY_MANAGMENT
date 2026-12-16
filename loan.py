class Loan:

    def __init__(self, loan_id, book, member, loan_date, due_date):
        self.loan_id = loan_id
        self.book = book
        self.member = member
        self.loan_date = loan_date
        self.due_date = due_date
        self.return_date = None

    def display_loan_details(self):
        print("Loan ID:", self.loan_id)
        print("Book:", self.book.title)
        print("Member:", self.member.name)
        print("Loan Date:", self.loan_date)
        print("Due Date:", self.due_date)
        print("Return Date:", self.return_date)

    def complete_return(self, return_date):
        self.return_date = return_date
        print("Book returned successfully.")


