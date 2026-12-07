from book import Book

class Main:

    def showMenu(self):
        books = {}

        while True:
            print("\n1.Add Book")
            print("2.Delete Book")
            print("3.Display Book")
            print("4.Search Book")
            print("5.Exit")

            choice = int(input("Enter choice: "))

            if choice == 1:
                bid = int(input("Enter ID: "))

                if bid in books:
                    print("Book Already Exists")
                else:
                    name = input("Enter Name: ")
                    price = float(input("Enter Price: "))
                    author = input("Enter Author: ")

                    books[bid] = Book(bid, name, price, author)
                    print("Book Added Successfully")

            elif choice == 2:
                bid = int(input("Enter ID: "))

                if bid in books:
                    del books[bid]
                    print("Book Deleted")
                else:
                    print("Book Not Found")

            elif choice == 3:
                if len(books) == 0:
                    print("No Books Available")
                else:
                    for b in books.values():
                        print(b)

            elif choice == 4:
                bid = int(input("Enter ID: "))

                if bid in books:
                    print(books[bid])
                else:
                    print("Book Not Found")

            elif choice == 5:
                print("Goodbye")
                break

            else:
                print("Invalid Choice")


m = Main()
m.showMenu()