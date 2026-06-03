books = []

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        title = input("Enter Book Name: ")
        author = input("Enter Author Name: ")

        book = {
            "title": title,
            "author": author,
            "issued": False
        }

        books.append(book)

        print("Book Added Successfully!")

    elif choice == "2":

        if len(books) == 0:
            print("No Books Available")

        else:

            for book in books:

                status = "Issued" if book["issued"] else "Available"

                print(
                    "Book:", book["title"],
                    "| Author:", book["author"],
                    "| Status:", status
                )

    elif choice == "3":

        search_book = input("Enter Book Name: ")

        found = False

        for book in books:

            if book["title"].lower() == search_book.lower():

                status = "Issued" if book["issued"] else "Available"

                print("\nBook Found")
                print("Book:", book["title"])
                print("Author:", book["author"])
                print("Status:", status)

                found = True
                break

        if found == False:
            print("Book Not Found")

    elif choice == "4":

        issue_book = input("Enter Book Name: ")

        found = False

        for book in books:

            if book["title"].lower() == issue_book.lower():

                if book["issued"] == False:

                    book["issued"] = True
                    print("Book Issued Successfully!")

                else:
                    print("Book Already Issued")

                found = True
                break

        if found == False:
            print("Book Not Found")

    elif choice == "5":

        return_book = input("Enter Book Name: ")

        found = False

        for book in books:

            if book["title"].lower() == return_book.lower():

                if book["issued"] == True:

                    book["issued"] = False
                    print("Book Returned Successfully!")

                else:
                    print("Book Already Available")

                found = True
                break

        if found == False:
            print("Book Not Found")

    elif choice == "6":

        delete_book = input("Enter Book Name: ")

        found = False

        for book in books:

            if book["title"].lower() == delete_book.lower():

                books.remove(book)

                print("Book Deleted Successfully!")

                found = True
                break

        if found == False:
            print("Book Not Found")

    elif choice == "7":

        print("Thank You!")
        break

    else:

        print("Invalid Choice")