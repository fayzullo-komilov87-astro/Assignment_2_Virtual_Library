using System;

public class Loan
{
    public Book Book { get; }
    public Member Member { get; }
    public DateTime BorrowedOn { get; }
    public DateTime? ReturnedOn { get; private set; }
    public bool IsActive => ReturnedOn == null;

    public Loan(Book book, Member member)
    {
        Book = book;
        Member = member;
        BorrowedOn = DateTime.Today;
    }

    public void Close()
    {
        if (!IsActive)
            throw new InvalidOperationException("This loan has already been returned.");

        ReturnedOn = DateTime.Today;
    }
}
