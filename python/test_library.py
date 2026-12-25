import unittest
from datetime import date
from main import Book, Member, Loan, Library


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.library = Library()
        self.book = self.library.add_book("The Time Machine", "H. G. Wells")
        self.member = self.library.register_member("Anna")

    def test_book_object(self):
        self.assertIsInstance(self.book, Book)
        self.assertEqual(self.book.title, "The Time Machine")
        self.assertTrue(self.library.is_available(self.book))

    def test_member_object_and_unique_ids(self):
        second = self.library.register_member("Adam")
        self.assertIsInstance(second, Member)
        self.assertNotEqual(second.member_id, self.member.member_id)

    def test_borrow_creates_loan_with_object_references(self):
        loan = self.library.borrow_book(self.book.book_id, self.member.member_id)
        self.assertIsInstance(loan, Loan)
        self.assertIs(loan.book, self.book)
        self.assertIs(loan.member, self.member)
        self.assertEqual(loan.borrowed_on, date.today())
        self.assertTrue(loan.is_active)
        self.assertFalse(self.library.is_available(self.book))

    def test_duplicate_borrow_rejected(self):
        self.library.borrow_book(self.book.book_id, self.member.member_id)
        with self.assertRaises(ValueError):
            self.library.borrow_book(self.book.book_id, self.member.member_id)
        self.assertEqual(len(self.library.loans), 1)

    def test_return_and_borrow_again_preserves_history(self):
        first = self.library.borrow_book(self.book.book_id, self.member.member_id)
        self.assertIs(self.library.return_book(self.book.book_id), first)
        self.assertEqual(first.returned_on, date.today())
        self.assertTrue(self.library.is_available(self.book))
        second = self.library.borrow_book(self.book.book_id, self.member.member_id)
        self.assertIsNot(first, second)
        self.assertEqual(len(self.library.loans), 2)
        self.assertFalse(first.is_active)
        self.assertTrue(second.is_active)

    def test_return_without_loan_rejected(self):
        with self.assertRaises(ValueError):
            self.library.return_book(self.book.book_id)

    def test_invalid_book_id(self):
        with self.assertRaises(ValueError):
            self.library.borrow_book(99, self.member.member_id)

    def test_invalid_member_id(self):
        with self.assertRaises(ValueError):
            self.library.borrow_book(self.book.book_id, 99)
        self.assertTrue(self.library.is_available(self.book))

    def test_empty_book_details(self):
        with self.assertRaises(ValueError):
            self.library.add_book(" ", "")
        self.assertEqual(len(self.library.books), 1)

    def test_empty_member_name(self):
        with self.assertRaises(ValueError):
            self.library.register_member(" ")
        self.assertEqual(len(self.library.members), 1)

    def test_duplicate_return_rejected(self):
        self.library.borrow_book(self.book.book_id, self.member.member_id)
        self.library.return_book(self.book.book_id)
        with self.assertRaises(ValueError):
            self.library.return_book(self.book.book_id)


if __name__ == "__main__":
    unittest.main()
