
from book import Book
from member import Member
from library import Library

my_library = Library()


book1 = Book("B001", "Python Basics", "John Smith", "Programming")
book2 = Book("B002", "Database Systems", "Mary Jones", "Technology")

member1 = Member("M001", "Sam", "sam@gmail.com", "0712345678")

my_library.add_book(book1)
my_library.add_book(book2)
my_library.save_books()
my_library.add_member(member1)
my_library.save_members()

while True:

    print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
    print("1. Search for a book")
    print("2. Search for a member")
    print("3. Borrow a book")
    print("4. Return a book")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        search = input("Enter book title or ID: ")
        print(my_library.search_book(search))

    elif choice == "2":
        search = input("Enter member name or ID: ")
        print(my_library.search_member(search))

    elif choice == "3":
        book_id = input("Enter book ID: ").upper()
        member_id = input("Enter member ID: ").upper()
        print(my_library.borrow_book(book_id, member_id))

    elif choice == "4":
        book_id = input("Enter book ID: ").upper()
        member_id = input("Enter member ID: ").upper()
        print(my_library.return_book(book_id, member_id))

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Try again.")
