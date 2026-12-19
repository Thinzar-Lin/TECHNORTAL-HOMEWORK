books_list = [
    {
        'id' : 'book1',
        'title' : 'Python Book',
        'author' : 'Phyo Phyo',
        'pages' : 250
    },
    {
        'id' : 'book2',
        'title' : 'Java Book',
        'author' : 'Aung Aung',
        'pages' : 300
    },
    {
        'id' : 'book3',
        'title' : 'Note JS Book',
        'author' : 'Kaung Kaung',
        'pages' : 350
    }
]

running = True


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
    #book list
    if operation == 1:
        print("***Book Lists***")
        print(f"Book ID \t Title \t\t Author \t\t Pages")
        for books in (books_list):
            print(f"{books['id']}\t\t {books['title']} \t {books['author']} \t\t {books['pages']}") 
    #find book
    elif operation == 2:
        found = False
        book_id = input("\n=>Enter you wanna find your book ID => ")
        for book in books_list:
            if book_id == book['id']:
                print(f"ID\t : {book['id']}")
                print(f"Title\t : {book['title']}")
                print(f"Author\t : {book['author']}")
                print(f"Pages\t : {book['pages']}")
                found = True
                break
        if not found:
            print(f"\nThis book does not exit in this library")

    elif operation == 3:
        #add new book
        last_book = books_list[-1]
        last_id = last_book['id'] #book3
        prefix_text = last_id[0:4] #book #string slicing သုံးပြီး id ကို manual မဟုတ်ဘဲ တိုးစေဖို့ slicingလုပ်တယ်
        real_id = int(last_id[4:]) #3
        actual_id = real_id + 1  #4
        id = prefix_text + str(actual_id)
        title = input("Enter book title :")
        author = input("Enter book author :")
        pages = int(input("Enter book pages :"))
        new_book = {
            'id' : id,
            'title' : title,
            'author' : author,
            'pages' : pages
        }
        books_list.append(new_book)
        print("\nYour New Book is Successfully Added!")

    elif operation == 4:
        #delete book
        print("***Book Lists***")

        for index,books in enumerate(books_list):
            print(f"{index + 1 } : {books}")

        index = int(input("Enter book number => ")) - 1
        books_list.pop(index)
        print("\nBook is deleted successfully")

    elif operation == 5:
        #exit from program
        running = False
        print(f"\nThanks for using our LMS Program")

    else:
        print("Invalid Operation!!!")








