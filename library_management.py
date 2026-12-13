
class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        self.books[book] = True
        print("Book added")

    def remove_book(self, book):
        if book in self.books:
            if self.books[book]:
                del self.books[book]
                print("Book removed")
            else:
                print("Book is currently issued")
        else:
            print("Book not found")

    def issue_book(self, book):
        if book in self.books and self.books[book]:
            self.books[book] = False
            print("Book issued successfully")
        else:
            print("Book unavailable")

    def return_book(self, book):
        if book in self.books and not self.books[book]:
            self.books[book] = True
            print("Book returned successfully")
        else:
            print("Invalid return")

    def display_books(self):
        for book, available in self.books.items():
            status = "Available" if available else "Issued"
            print(book, "-", status)

library = Library()

while True:
    print("\n1.Add 2.Remove 3.Issue 4.Return 5.Display 6.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        library.add_book(input("Enter book name: "))
    elif choice == "2":
        library.remove_book(input("Enter book name: "))
    elif choice == "3":
        library.issue_book(input("Enter book name: "))
    elif choice == "4":
        library.return_book(input("Enter book name: "))
    elif choice == "5":
        library.display_books()
    elif choice == "6":
        break
    else:
        print("Invalid choice")