# Day3

#Library Management System 

#What I learned


#Creating A Dictionary

Library = {
 "Educational" : [
 "Black Holes: The Key to Understanding the Universe",
     "The Man Who Counted",
     "H2O: A Biography of Water",
     ],

"History": [
   "From Plassey to Partition",
    " India’s War",
    "Himalayan Blunder "
],

"Biography": [
   "The Story Of My Experiments with Truth"
   "WINGS OF FIRE: AN AUTOBIOGRAPHY BY A. P. J. ABDUL KALAM",
"THE ACCIDENTAL PRIME MINISTER BY SANJAYA BARU"
],

"books": [
    "THE GUIDE BY R.K. NARAYAN",
    "UNTOUCHABLE BY MULK RAJ ANAND",
    "TRAIN TO PAKISTAN BY KHUSHWANT SINGH",
    "THE ROOM ON THE ROOF BY RUSKIN BOND",
    "THE GOD OF SMALL THINGS BY ARUNDHATI ROY"
],

}



#Displying Available books in Library

def view_books():
    

    for genre in Library:
        print(genre)
        
        for book in Library[genre]:
            print(" ",book)
    
            
view_books()

#Search books 

def search_books():

    search = input("Enter the book name: ")

    for genre in Library:
        for book in Library[genre]:
            if book.lower() == search.lower():
                print("Book found!")
                print("Genre:", genre)
                print("Book:", book)
                return   
                
            
    print("Book Not Found!")

search_books()


#Creating a list for Borrowed Books

borrowed_books = []

#Borrow books

def borrow_books():

    search = input("Enteer the book name to Borrow: ")

    for genre in Library:
        for book in Library[genre]:
            if book.lower() == search.lower():
                borrowed_books.append({
                    "book": book,
                    "genre": genre
                })

                Library[genre].remove(book)

                print("\nBook borrowed successfully!")
                print("Book:", book)

                return

    print("\nBook Not Available!")

borrow_books()

# Return Book

def return_book():

    search = input("Enter the book name to return: ")

    for borrowed in borrowed_books:

        if borrowed["book"].lower() == search.lower():

            Library[borrowed["genre"]].append(borrowed["book"])

            borrowed_books.remove(borrowed)

            print("\nBook returned successfully!")
            print("Book:", borrowed["book"])

            return

    print("\nThis book was not borrowed!")


# Menu

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. View Books")
    print("2. Search Book")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        view_books()

    elif choice == "2":
        search_books()

    elif choice == "3":
        borrow_book()

    elif choice == "4":
        return_book()

    elif choice == "5":
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice! Please try again.")










