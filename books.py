books =[
    {
        'isbn' : 100,
        'title': "python prolgramming ",
        'Author':"Ramesh babu",
        'genre' : "education",
        'copies': 3
    },
    {
        'isbn' : 101,
        'title':"2 states",
        'Author':"Chetan Bhagat",
        'genre': "Romcom",
        'copies': 2
    },
    {
        'isbn' : 103,
        'title':"Ghost stories",
        'Author':"Ram",
        'genre': "Horror",
        'copies': 3
    },
    {
        'isbn' : 102,
        'title':"light up your day",
        'Author':"Robin sharma",
        'genre': "self",
        'copies': 0
    },
     {
        'isbn' : 104,
        'title':"your day",
        'Author':"Robin sharma",
        'genre': "self",
        'copies': 0
    }
]

Member_ID=[
    {
        'M_id': 6883,
        'name' :"Sanjana",
        'borrow' : [100,103]
    },
    {
        'M_id': 6884,
        'name' :"Sanju",
        'borrow' : [101]
    }
]

issued_books = [
    {
        'M_id': 6883, 
        'isbn': 100
    },
    {
        'M_id': 6884,
        'isbn': 101
    },
    {
        'M_id': 6885,
        'isbn': 103
    },
    {
        'M_id': 6886,
        'isbn': 103
    },
    {
        'M_id': 6887,
        'isbn': 103
    }
]

#================ adding the book==============
def add_book(isbn,title,Author,genre,copies):
    for book in books:
        if book['isbn'] == isbn:
            print("isbn number is already present!!!!!!!!")
            return
    new_book ={
        'isbn' : isbn,
        'title': title,
        'Author': Author,
        'genre': genre,
        'copies': copies
    }
    books.append(new_book)
    print("entered the book Successfully")
#=============Registered member==========
def register_member(M_id,name):
    
    for member in Member_ID:
        if member['M_id'] == M_id:
            print("Member already exists!")
            return

    new_member = {
        'M_id': M_id,
        'name': name,
        'borrow': []
    }
    Member_ID.append(new_member)
    print("Member registered successfully")


#===============issued book===========
def issued_book(M_id, isbn):

    selected_member = None
    selected_book = None

    # =to find member by member _ID============
    for member in Member_ID:
        if member['M_id'] == M_id:
            selected_member = member
            break

    if selected_member is None:
        print("Member not found!")
        return

    # ==find book from books list===
    for book in books:
        if book['isbn'] == isbn:
            selected_book = book
            break

    if selected_book is None:
        print("Book not found!")
        return

    #===check copies from books==
    if selected_book['copies'] == 0:
        print("No copies available")
        return

    selected_book['copies'] = selected_book['copies'] - 1  # =-
    selected_member['borrow'].append(isbn)

    print("Book issued successfully")

#==================Return book=================
def return_book(M_id, isbn):
    selected_member = None
    selected_book = None

    # =to find member by member _ID===
    for member in Member_ID:
        if member['M_id'] == M_id:
            selected_member = member
            break

    if selected_member is None:
        print("Member not found!")
        return

    # ==find book from books list===
    for book in books:
        if book['isbn'] == isbn:
            selected_book = book
            break

    if selected_book is None:
        print("Book not found!!!, book is not borrowed by the member!!!!!")
        return
    
    selected_member['borrow'].remove(isbn)
    selected_book['copies'] = selected_book['copies'] + 1
    

    print("Book returned successfully")




#================ Calculating Fine==============
def Calculate_fine(issued_date,returned_date):
    time_period = 15
    late_days = int(returned_date - issued_date)
    print(late_days)
    
    if late_days <= time_period:
        #print(late_days)
        print("no fine for you!!!!!!!!! please renewal it by the date or return the book****")
    else:
        last_day = late_days - 15
        print("over_days",last_day)
        fine_amount =(late_days - time_period) * 5   #5rs fine for each day
        print("Total fine amount = ",fine_amount)
    

waitlist= {
    102:[6883,6885],
    104:[6886]
}
#===============Adding member to Waitlist============
def add_member_to_list(M_id, isbn):
    for book in books:
        if book['isbn'] == isbn:
            if book['copies'] == 0:
                print("The book is not available right now, adding to waiting list...")
                print("The book number is", isbn)

                if M_id not in waitlist:
                    waitlist[isbn].append(M_id)
                    print("Member is added to waitlist successfully!!!")
                else:
                    print("Member is already in the waitlist")
            else:
                print("Book is available in the library!!")
            return

    print("book not found")
#================== member summary==========
def view_member_summary(M_id):
    for member in Member_ID:
        if member['M_id'] == M_id:
            print("member found!!!!!!!!!!")
            print("member name:" , member['name'])
            print("Borrowed books:",member['borrow'])
            print("Total Borrowed:", len(member['borrow']))
            break

        elif member['M_id'] != M_id:
            print("member not found!!!!!")
            break
            

#===================popular books=============
def get_popular_books():
    count= {}
    for i in issued_books:
        isbn = i['isbn']
        if isbn in count:
            count[isbn] += 1
        else:
            count[isbn] = 1
    print(count)
    popular_book = (max(count))
    print(" the popular_book in this library is",popular_book)
    for x in books:
        if x['isbn'] == popular_book:
            print("***********Details of popular book*************")
            print("book:", x['title'])
            print("Author:", x['Author'])
            print("genre:", x['genre'])
            print("issued times:",count[popular_book])


#===========viewing all the books in thne library==========
def view_all_books():
    print("*****Library books*******")
    for book in books:
        print("ISBN:",book['isbn'])
        print("title:",book['title'])
        print("Author:",book['Author'])
        print("genre:",book['genre'])
        print("Copies:",book['copies'])
        print("*" * 20)




