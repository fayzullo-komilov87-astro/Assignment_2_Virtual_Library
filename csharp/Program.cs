using System;
using System.Text;

class Program
{
    static int ReadId(string prompt)
    {
        Console.Write(prompt);
        string? value = Console.ReadLine();
        if (value == null)
            throw new System.IO.EndOfStreamException();
        if (!int.TryParse(value, out int id))
            throw new ArgumentException("Please enter a valid ID.");
        return id;
    }

    static string ReadText(string prompt)
    {
        Console.Write(prompt);
        return Console.ReadLine() ?? throw new System.IO.EndOfStreamException();
    }

    static Library CreateSampleLibrary()
    {
        Library library = new Library();
        library.AddBook("Pride and Prejudice", "Jane Austen");
        library.AddBook("Frankenstein", "Mary Shelley");
        library.AddBook("The Time Machine", "H. G. Wells");
        library.RegisterMember("Anna");
        library.RegisterMember("Adam");
        return library;
    }

    static void Main()
    {
        Console.OutputEncoding = Encoding.UTF8;
        Library library = CreateSampleLibrary();

        while (true)
        {
            Console.WriteLine("\n=== Virtual Library ===");
            Console.WriteLine("1. List books");
            Console.WriteLine("2. List members");
            Console.WriteLine("3. Borrow a book");
            Console.WriteLine("4. Return a book");
            Console.WriteLine("5. Loan history");
            Console.WriteLine("6. Add a book");
            Console.WriteLine("7. Register a member");
            Console.WriteLine("0. Exit");
            Console.Write("Select an option: ");
            string? choice = Console.ReadLine();

            if (choice == null)
                return;

            try
            {
                switch (choice.Trim())
                {
                    case "1":
                        foreach (Book book in library.Books)
                        {
                            string status = library.IsAvailable(book) ? "Available" : "On loan";
                            Console.WriteLine($"{book.BookId}. {book.Title} — {book.Author} [{status}]");
                        }
                        break;

                    case "2":
                        foreach (Member member in library.Members)
                            Console.WriteLine($"{member.MemberId}. {member.Name}");
                        break;

                    case "3":
                    {
                        int bookId = ReadId("Enter book ID: ");
                        int memberId = ReadId("Enter member ID: ");
                        Loan loan = library.BorrowBook(bookId, memberId);
                        Console.WriteLine($"Borrowed: {loan.Book.Title} by {loan.Member.Name}.");
                        break;
                    }

                    case "4":
                    {
                        int bookId = ReadId("Enter book ID: ");
                        Loan loan = library.ReturnBook(bookId);
                        Console.WriteLine($"Returned: {loan.Book.Title}.");
                        break;
                    }

                    case "5":
                        if (library.Loans.Count == 0)
                            Console.WriteLine("No loans recorded.");

                        foreach (Loan loan in library.Loans)
                        {
                            string status = loan.IsActive
                                ? "Active"
                                : $"Returned on {loan.ReturnedOn:yyyy-MM-dd}";
                            Console.WriteLine($"{loan.Book.Title} | {loan.Member.Name} | Borrowed on {loan.BorrowedOn:yyyy-MM-dd} | {status}");
                        }
                        break;

                    case "6":
                    {
                        string title = ReadText("Enter book title: ");
                        string author = ReadText("Enter author: ");
                        Book book = library.AddBook(title, author);
                        Console.WriteLine($"Book added with ID {book.BookId}.");
                        break;
                    }

                    case "7":
                    {
                        string name = ReadText("Enter member name: ");
                        Member member = library.RegisterMember(name);
                        Console.WriteLine($"Member registered with ID {member.MemberId}.");
                        break;
                    }

                    case "0":
                        Console.WriteLine("Goodbye!");
                        return;

                    default:
                        Console.WriteLine("Error: Invalid menu option.");
                        break;
                }
            }
            catch (ArgumentException error)
            {
                Console.WriteLine($"Error: {error.Message}");
            }
            catch (InvalidOperationException error)
            {
                Console.WriteLine($"Error: {error.Message}");
            }
            catch (System.IO.EndOfStreamException)
            {
                Console.WriteLine("\nGoodbye!");
                return;
            }
        }
    }
}
