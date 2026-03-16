from books import add_book,register_member,issued_book,return_book,Calculate_fine,add_member_to_list,view_member_summary,get_popular_books,view_all_books
from datetime import datetime

def main():
    print('#' * 50)
    print('Central Library Management Tracker')
    print('#' * 50)
    print('''
        1. Add New Book
        2. REgister Member
        3. Issue book
        4. Return Book
        5. Calculate Fine
        6. Add Member to Waitlist
        7. View Member Summary
        8. View Popular Books
        9. View All Books in Library
        10. Exit
    ''')
    while True:
        choice = int(input("enter the choice:"))
#=================== to add new book======================
        if choice == 1:
            isbn = int(input("enter the isbn number:"))
            title = input("enter the title of the book:")
            Author = input("enter the Author name:")
            genre = input("enter the genre of the book:")
            copies =int(input("enter the copies of the book:"))
            add_book(isbn,title,Author,genre,copies)

#==================Registered Member===================
        elif choice == 2:
            M_id = int(input("enter the member Id of the person:"))
            name = input("enter the name of the person:")
            register_member(M_id,name)

#==================Issued Book====================
        elif choice == 3:
            M_id = int(input("enter thne Membder id of the person:"))
            isbn =int(input("enter the isbn number:"))
            issued_book(M_id,isbn)

#======================= Returned book===============

        elif choice == 4:
            M_id = int(input("enter thne Membder id of the person:"))
            isbn =int(input("enter the isbn number:"))
            return_book(M_id,isbn)

#=======================Calculating Fine================

        elif choice == 5:
            issued_date = int(input("enter the date(dd-mm-yyyy):"))
            returned_date = int(input("enter the returned date(dd-mm-yyyy):"))
            Calculate_fine(issued_date,returned_date)

#===================adding member to waiting list==========
        elif choice == 6:
            M_id = int(input("enter thne Membder id of the person:"))
            isbn =int(input("enter the isbn number:"))
            add_member_to_list(M_id,isbn)

#================ Member summary====================
        elif choice == 7:
            M_id = int(input("enter the member ID:"))
            view_member_summary(M_id) 

#============ getting the popular books===========
        elif choice == 8:
            get_popular_books()

#============== viewing all the books in lobrary==========
        elif choice == 9:
            view_all_books()

 #======================exited============================           
        elif choice == 10:
            print("*****exited******")
            
        else:
            print("invalid number.............please enter valid number!!!!!!!!!!!")


if __name__ == "__main__":
    main()