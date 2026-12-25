using System;
using System.Collections.Generic;

public class Library
{
    private readonly List<Book> books = new List<Book>();
    private readonly List<Member> members = new List<Member>();
    private readonly List<Loan> loans = new List<Loan>();

    public IReadOnlyList<Book> Books => books.AsReadOnly();
    public IReadOnlyList<Member> Members => members.AsReadOnly();
    public IReadOnlyList<Loan> Loans => loans.AsReadOnly();

    public Book AddBook(string title, string author)
    {
        if (string.IsNullOrWhiteSpace(title) || string.IsNullOrWhiteSpace(author))
            throw new ArgumentException("Title and author cannot be empty.");

        Book book = new Book(books.Count + 1, title.Trim(), author.Trim());
        books.Add(book);
        return book;
    }

    public Member RegisterMember(string name)
    {
        if (string.IsNullOrWhiteSpace(name))
            throw new ArgumentException("Member name cannot be empty.");

        Member member = new Member(members.Count + 1, name.Trim());
        members.Add(member);
        return member;
    }

    public Book FindBook(int bookId)
    {
        foreach (Book book in books)
            if (book.BookId == bookId)
                return book;

        throw new ArgumentException("Book ID not found.");
    }

    public Member FindMember(int memberId)
    {
        foreach (Member member in members)
            if (member.MemberId == memberId)
                return member;

        throw new ArgumentException("Member ID not found.");
    }

    public Loan? ActiveLoan(Book book)
    {
        foreach (Loan loan in loans)
            if (loan.Book == book && loan.IsActive)
                return loan;

        return null;
    }

    public bool IsAvailable(Book book)
    {
        return ActiveLoan(book) == null;
    }

    public Loan BorrowBook(int bookId, int memberId)
    {
        Book book = FindBook(bookId);
        Member member = FindMember(memberId);

        if (!IsAvailable(book))
            throw new InvalidOperationException("This book is already on loan.");

        Loan loan = new Loan(book, member);
        loans.Add(loan);
        return loan;
    }

    public Loan ReturnBook(int bookId)
    {
        Book book = FindBook(bookId);
        Loan? loan = ActiveLoan(book);

        if (loan == null)
            throw new InvalidOperationException("This book is not currently on loan.");

        loan.Close();
        return loan;
    }
}
