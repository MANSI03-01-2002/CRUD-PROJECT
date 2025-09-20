#user file
#user can buy ticket , cancel ticket, etc
import mysql.connector
con = mysql.connector.connect(host = "localhost",
                              username = "root",
                              passwd = "Sanskrati(1122)",
                              database = "bookmyshow")

cur = con.cursor()
def cancel_ticket(username):
    query = "select * from booking_availability \
             where user_name = %s "
    data = (username,)
    cur.execute(query,data)
    records = cur.fetchall()
    print(records)
    for i in records:
        print("Refrence Id:",i[0])
        print("Movie Id :",i[1])
        print("Date :",i[2])
        print("seat booked :",i[4])
        print()
    refrence_id = int(input("enter id that u want to cancel:"))
    for i in records:
         if i[0] == refrence_id :
             movie_id = i[1]
             date = i[2]
             total_seats = i[3]
             seat_booked = i[4]
             available_seat = i[5]
             break
             
    query = "insert into booking_availability(movie_id,\
               booking_date, total_seats,seats_booked,\
               available_seats,user_name,status)\
            values (%s,%s,%s,%s,%s,%s,%s) "
    data = (movie_id,date,total_seat,-seat_booked,
                    available_seat+seat_booked,
                    username,"Cancel")
    cur.execute(query,data)
    con.commit()
    print("Ticket Cancelled\n\n\n")
    










def book_ticket(username):
    movie = input("enter movie name :")
    date = input("enter date (yyyy-mm-dd) ")
    query = "select * from movies where title = %s "
    data = (movie,)
    cur.execute(query,data)
    record = cur.fetchone()
    movie_id = record[0]
    price = record[4]
    total_seat = record[5]
    query = "select * from booking_availability where \
        movie_id = %s and booking_date = %s "
    data = (movie_id , date)
    cur.execute(query,data)
    records = cur.fetchall()
    print(records)
    if records: #[],(),{}0
        sum = 0
        for i in records :
            sum = sum + i[4]
        remain = total_seat - sum
        print("Total seat Available : ",remain)   
    else :
        remain = total_seat
        print("Total seat Available : ",remain)#90
    num = int(input("how many :"))
    if num > remain:
        print("not enough seat")
    else:
        print("total price :",price*num)
        choice = input("do u want to continue type 'y':")
        if choice == 'y':
           query = "insert into booking_availability(movie_id,\
               booking_date, total_seats,seats_booked,\
               available_seats,user_name,status)\
            values (%s,%s,%s,%s,%s,%s,%s) "
           data = (movie_id,date,total_seat,num,remain-num,
                    username,"Booking")
           cur.execute(query,data)
           con.commit()

           print("ticket booked")
    
           

        else:
           pass
    
 
def display_movies():
    query = "select * from movies"
    cur.execute(query)
    data = cur.fetchall()
    for i in data :
        print("-"*20)
        print("Movie id",i[0])
        print("Movie Name",i[1])
        print("Movie Genre",i[2])
        print("Movie Release Date",i[3])
        print("Ticket Price",i[4])
        print("Seat Available",i[5])
        print("-"*20)
        print()


def search_data():
    title=input("enter movie name :")
    query="select * from movies where title = %s"
    data = (title,)
    cur.execute(query,data)
    d = cur.fetchone()
    print("name",d[1])
    print("ticket_price",d[4])
    print("release_date",d[5])
    print("*"*10,"-"*20,"*"*10)




def user_dashboard(username):
    print("*"*10,"-"*20,"*"*10)
    print("*"*10,"Welcome ",username,"*"*10)
    print("*"*10,"-"*20,"*"*10)
    while True :
        print("enter 1 for display movies detail ")
        print("enter 2 for book a ticket ")
        print("enter 3 for cancel a ticket ")
        print("enter 4 --for read data ")
        print("enter 5 for exit ")
        choice = int(input("enter ur choice:"))
        if  choice == 1:
            display_movies()
        elif choice == 2:
            book_ticket(username)
        elif  choice == 3:
            cancel_ticket(username)
        elif choice == 4:
            pass
        elif choice == 5 :
            break
