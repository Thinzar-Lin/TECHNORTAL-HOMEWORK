books_list = ['Gone with the wind','Wuthering Heights','Emma','Java Book','Python Book']
running = True
found = False

print("=======================")
print("     Welcome to LMS     ")
print("1. View Books List")
print("2. Find Books")
print("3. Add New Book")
print("4. Delete Book")
print("5. Exit")
print("=======================")


while running:
    operation = int(input("\n=> Which operation do you wanna do ( 1 ---- 5 )? => "))
    if operation == 1:
        print("***Book Lists***")

        for index,books in enumerate(books_list):
            print(f"{index + 1 } : {books}") #enumerateက tuple နဲ့ ပြန်ပေးတာမို့ ပြန်ခွဲထုတ်ခြင်း

    elif operation == 2:
        book_name = input("\n=>Enter Book Name => ")
        for book in books_list:
            if book == book_name:
                print(f"{book_name} is found at index {books_list.index(book_name)}")
                found = True
                break
        if not found:
            print(f"\nThis book does not exit in this library")

    elif operation == 3:
        new_book = input("\n=>Enter New Book Name => ")
        books_list.append(new_book)
        print("\nNew Book Added Successfully")

    elif operation == 4:
        print("***Book Lists***")

        for index,books in enumerate(books_list):
            print(f"{index + 1 } : {books}")

        index = int(input("Enter book number => ")) - 1
        books_list.pop(index)
        print("\nBook is deleted successfully")

    elif operation == 5:
        running = False
        print(f"\nThanks for using our LMS Program")

    else:
        print("Invalid Operation!!!")








