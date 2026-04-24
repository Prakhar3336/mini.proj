#database
books = []
issued_books = []

#add_book function
def add_book():
    book_name = input("Enter the name of the book:")
    books.append(book_name)
    print(f"Book '{book_name}' added to the library.")
    author_name = input("Enter the name of the author:")
    print(f"author '{author_name}' added to the library.")

#show_books function
def show_books():
    if len(books) == 0:
        print("No books are available.")
    else:
        print("Books available in library:")
        for book in books:
            print(book)

#issue_book function
def issue_book():
    show_books()
    print("-" * 20)
    book_name = input("Enter the name of the book to issue:")
    if book_name in books:
        books.remove(book_name)
        issued_books.append(book_name)
        print(book_name, "has been issued.")
    else:
        print("Book not available in library.")
    

#return_book function
def return_book():
    book_name = input("Enter the name of the book to return")
    if book_name in issued_books:
        issued_books.remove(book_name)
        books.append(book_name)
        print(book_name, "has been returned.")
    else:
        print("Book not found is issued books.")

def library():
    while True:
        print("Menu:")
        print("1. Add a book")
        print("2. Show books")
        print("3. Issue book")
        print("4. Return book")
        print("5. Exit")
        print("-" * 30)
        choice = int(input("Enter your choice:"))
        if choice == 1:
            add_book()
        elif choice == 2:
            show_books()
        elif choice == 3:
            issue_book()
        elif choice == 4:
            return_book()
        elif choice == 5:
            print("Exiting the library system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
