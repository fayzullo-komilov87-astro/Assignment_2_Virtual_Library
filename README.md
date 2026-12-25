# Assignment 2: Creating Classes and Objects — Virtual Library

Fundamentals of Object-Oriented Programming

A console application implemented in both Python and C# to manage a small virtual library.

## Object-oriented design

| Class | Responsibility |
| --- | --- |
| Book | Represents a book with an ID, title and author. |
| Member | Represents a registered library member with an ID and name. |
| Loan | Associates a Book with a Member, records the borrowing date and optionally the return date. |
| Library | Stores books, members and loans; registers entities, checks availability, lends books and processes returns. |

A library can contain many books, members and loans. Each Loan refers to one Book object and one Member object. A book can have multiple historical loans, but only one active loan at a time. Availability is derived from active loans, avoiding duplicated state.

## Features

- Display all books and their availability.
- Display registered members.
- Borrow an available book and associate it with a member.
- Return a borrowed book.
- Display active and completed loan history.
- Register additional books and members.
- Reject invalid IDs, duplicate active loans and invalid returns.

The applications start with three sample books and two sample members. All data is held in memory during the session; no database or permanent storage is required.

## Running

### Python 3

```bash
python python/main.py
```

On Windows, `py python/main.py` is an alternative.

Run Python model tests:

```bash
python -m unittest discover -s python -p "test_*.py" -v
```

### C# (.NET 8 SDK)

```bash
dotnet run --project csharp/VirtualLibrary.csproj
```

The sample data is the same in both implementations.

## Example workflow

1. Select **1** to display the books.
2. Select **3**, enter book ID **1** and member ID **1** to borrow a book.
3. Select **1** again; book 1 is now marked On loan.
4. Select **4** and enter book ID **1** to return it.
5. Select **5** to view the completed loan with its dates.
6. Select **0** to exit.

## Git branches

- `main`: both implementations
- `python-solutions`: Python version and model tests
- `csharp-solutions`: C# version

## Publishing to GitHub

Create an empty GitHub repository named `OOP-assignment2`. Do not initialize a new README or .gitignore remotely. From the extracted folder containing `.git`, run:

```bash
git branch
git remote add origin https://github.com/YOUR_USERNAME/OOP-assignment2.git
git push -u origin main
git push origin python-solutions csharp-solutions
```

Replace YOUR_USERNAME with your GitHub username. Verify that your instructor can access the repository and submit the repository link in the assignment's submission field.

## Verification

The Python implementation includes automated model tests. Run the C# version with the .NET SDK and follow the example workflow before submitting.
