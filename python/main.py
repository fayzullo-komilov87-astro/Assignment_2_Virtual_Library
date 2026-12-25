"""Assignment 2: Virtual Library — classes and objects."""

from datetime import date


class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name


class Loan:
    def __init__(self, book, member):
        self.book = book
        self.member = member
        self.borrowed_on = date.today()
        self.returned_on = None

    @property
    def is_active(self):
        return self.returned_on is None

    def close(self):
        if not self.is_active:
            raise ValueError("This loan has already been returned.")
        self.returned_on = date.today()


class Library:
    def __init__(self):
        self.books = []
        self.members = []
        self.loans = []

    def add_book(self, title, author):
        if not title.strip() or not author.strip():
            raise ValueError("Title and author cannot be empty.")
        book = Book(len(self.books) + 1, title.strip(), author.strip())
        self.books.append(book)
        return book

    def register_member(self, name):
        if not name.strip():
            raise ValueError("Member name cannot be empty.")
        member = Member(len(self.members) + 1, name.strip())
        self.members.append(member)
        return member

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        raise ValueError("Book ID not found.")

    def find_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member
        raise ValueError("Member ID not found.")

    def active_loan(self, book):
        for loan in self.loans:
            if loan.book is book and loan.is_active:
                return loan
        return None

    def is_available(self, book):
        return self.active_loan(book) is None

    def borrow_book(self, book_id, member_id):
        book = self.find_book(book_id)
        member = self.find_member(member_id)
        if not self.is_available(book):
            raise ValueError("This book is already on loan.")
        loan = Loan(book, member)
        self.loans.append(loan)
        return loan

    def return_book(self, book_id):
        book = self.find_book(book_id)
        loan = self.active_loan(book)
        if loan is None:
            raise ValueError("This book is not currently on loan.")
        loan.close()
        return loan


def create_sample_library():
    library = Library()
    library.add_book("Pride and Prejudice", "Jane Austen")
    library.add_book("Frankenstein", "Mary Shelley")
    library.add_book("The Time Machine", "H. G. Wells")
    library.register_member("Anna")
    library.register_member("Adam")
    return library


def main():
    library = create_sample_library()

    while True:
        print("\n=== Virtual Library ===")
        print("1. List books")
        print("2. List members")
        print("3. Borrow a book")
        print("4. Return a book")
        print("5. Loan history")
        print("6. Add a book")
        print("7. Register a member")
        print("0. Exit")

        try:
            choice = input("Select an option: ").strip()

            if choice == "1":
                for book in library.books:
                    status = "Available" if library.is_available(book) else "On loan"
                    print(f"{book.book_id}. {book.title} — {book.author} [{status}]")

            elif choice == "2":
                for member in library.members:
                    print(f"{member.member_id}. {member.name}")

            elif choice == "3":
                book_id = int(input("Enter book ID: "))
                member_id = int(input("Enter member ID: "))
                loan = library.borrow_book(book_id, member_id)
                print(f"Borrowed: {loan.book.title} by {loan.member.name}.")

            elif choice == "4":
                book_id = int(input("Enter book ID: "))
                loan = library.return_book(book_id)
                print(f"Returned: {loan.book.title}.")

            elif choice == "5":
                if not library.loans:
                    print("No loans recorded.")
                for loan in library.loans:
                    status = "Active" if loan.is_active else f"Returned on {loan.returned_on}"
                    print(f"{loan.book.title} | {loan.member.name} | "
                          f"Borrowed on {loan.borrowed_on} | {status}")

            elif choice == "6":
                title = input("Enter book title: ")
                author = input("Enter author: ")
                book = library.add_book(title, author)
                print(f"Book added with ID {book.book_id}.")

            elif choice == "7":
                name = input("Enter member name: ")
                member = library.register_member(name)
                print(f"Member registered with ID {member.member_id}.")

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Error: Invalid menu option.")

        except ValueError as error:
            print(f"Error: {error}")
        except EOFError:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
