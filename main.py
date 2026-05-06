class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False  # By default, a new book is available

    def display_info(self):
        # A quick way to format how the book looks when printed
        status = "Checked Out" if self.is_borrowed else "Available"
        return f"'{self.title}' by {self.author} - [{status}]"

        class Library:
    def __init__(self):
        self.books = []  # This list will store our Book objects

    def add_book(self, title, author):
        new_book = Book(title, author)
        self.books.append(new_book)
        print(f"Success: '{title}' has been added to the library!")

    def view_books(self):
        if not self.books:
            print("The library is currently empty.")
            return
        
        print("\n--- Library Catalog ---")
        for book in self.books:
            print(book.display_info())
        print("-----------------------\n")

    # TODO: Step 2.1 - Write the borrow_book method
    def borrow_book(self, title):
        pass # You will write this logic!

    # TODO: Step 2.2 - Write the return_book method
    def return_book(self, title):
        pass # You will write this logic!

        def main():
    my_library = Library() # Create our library manager
    
    # Add a couple of default books just for testing
    my_library.add_book("1984", "George Orwell")
    my_library.add_book("The Hobbit", "J.R.R. Tolkien")

    while True:
        print("\n=== WELCOME TO THE LIBRARY ===")
        print("1. Add a Book")
        print("2. View All Books")
        print("3. Borrow a Book")
        print("4. Return a Book")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            my_library.add_book(title, author)
            
        elif choice == '2':
            my_library.view_books()
            
        elif choice == '3':
            title = input("Enter the title of the book to borrow: ")
            my_library.borrow_book(title)
            
        elif choice == '4':
            title = input("Enter the title of the book to return: ")
            my_library.return_book(title)
            
        elif choice == '5':
            print("Goodbye!")
            break # This exits the while loop and ends the program
            
        else:
            print("Invalid input. Please enter a number between 1 and 5.")

# This tells Python to run the main() function when you run the file
if __name__ == "__main__":
    main()