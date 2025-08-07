class library:
    def __init__(self, List_of_Books, name):
        self.bookslist = List_of_Books
        self.name = name
        self.lendDict = {}

    def displayAvailableBooks(self):
        print(f"We have following books in our library : {self.name}")
        for book in self.bookslist:
            print(book)

    def lendBook(self, user, book):
        if book not in self.bookslist:
            print("Sorry,we don't have this book in our library")
        elif book in self.lendDict:
            print(f"The book is already being used by {self.lendDict[book]}")
        else:
            self.lendDict[book] = user
            print(
                "Lender-Book database has been updated. You can take the book now."
            )
        
    def addBook(self, book):
        self.bookslist.append(book)
        print(f"{book} has been added to the book list.")

    def returnBook(self, book):
        if book in self.lendDict:
            del self.lendDict[book]
            print("Book has been returned successfully.")
        else:
            print("That book was not lent out from this library.")


    if __name__ == "__main__":  
       books = Library(["Harry Potter", "python", "C++", "Java"], "The Upskilling Library")
       user_name = input("  Welcome! Enter your name: ")

       while True:
            print(
                f"\nHello {user_name} Welcome to {books.name} Library! Please choose an option:\n"
            )
            print("1. Display books")
            print("2. Lend book")
            print("3. Add book")
            print("4. Return book")
            print("5. Exit")
            user_choice = input("Enter your choice: ")
            if user_choice == "1":
                books.displayAvailableBooks()
            elif user_choice == "2":
                book_name = input("Enter the name of the book you want to lend: ")
                books.lendBook(user_name, book_name)
            elif user_choice == "3":
                new_book = input("Enter the name of the book you want to add: ")
                books.addBook(new_book)
            elif user_choice == "4":
                return_book = input("Enter the name of the book you want to return: ")
                books.returnBook(return_book)
            elif user_choice == "5":
                print("Thank you for using the library system. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

            
            
