#admin functionality:->
#create, read , update , delete(CRUD)

import mysql.connector
con = mysql.connector.connect(host="localhost",
                              username="root",
                              passwd="Sanskrati(1122)",
                              database="bookmyshow")

cur=con.cursor()


def insert_data():
    n=int(input("how many records do yo want to insert:"))
    for i in range(n):
        title=input("enter movie_name:")
        genre=input("enter genre:")
        date=input("enter date('yyyy-mm-dd):")
        price=float(input("enter price:"))
        seat=int(input("enter number of seat:"))
        data=data=(title,genre,date,price,seat)
        query="insert into movies(title,genre,release_date,ticket_price,\
        seat_avaliable)values(%s ,%s,%s,%s,%s)"
        cur.execute(query,data)
        con.commit()

def update_data():
    movie_id=int(input("enter id:"))
    print("1 for update title")
    print("2 for update relase_date")
    print("3 for update genre")
    print("4 for update ticket_price")
    print("5 for update  seat_available")
    choice = int(input("enter ur choice:"))
    if  choice == 1:
            movie = input("enter new title:")
            query = "update movies set title = %s where movie_id = %s "
            data = (movie,movie_id)
            cur.execute(query,data)
            con.commit()
            print("title updated")
            
    elif choice == 2:
            movie = input("enter new release_date:")
            query = "update movies set release_date = %s where movie_id = %s "
            data = (movie,movie_id)
            cur.execute(query,data)
            con.commit()
            print("release_date updated")
           
    elif  choice == 3:
            movie = input("enter new genre:")
            query = "update movies set genre= %s where movie_id = %s "
            data = (movie,movie_id)
            cur.execute(query,data)
            con.commit()
            print("genre updated")
            
    elif choice == 4:
         movie = input("enter new ticket_price:")
         query = "update movies set ticket_price  = %s where movie_id = %s "
         data = (movie,movie_id)
         cur.execute(query,data)
         con.commit()
         print("ticket_price updated")
         
    elif choice == 5 :
         movie = input("enter new seat_available: ")
         query = "update movies set seat_available  = %s where movie_id = %s "
         data = (movie,movie_id)
         cur.execute(query,data)
         con.commit()
         print("seat_available updated")
         

def delete_data():
    movie_id=int(input("enter id:"))
    query="delete from movies where movie_id = %s"
    data = (movie_id,)
    cur.execute(query,data)
    con.commit()
    

            
                               
def admin_dashboard():
    print("*"*10,"-"*20,"*"*10)
    print("*"*10,"Welcome Admin","*"*10)
    print("*"*10,"-"*20,"*"*10)
    while True :
        print("enter 1 for insert data ")
        print("enter 2 for update data ")
        print("enter 3 for delete data ")
        print("enter 4 for search data ")
        print("enter 5 for exit ")
        choice = int(input("enter ur choice:"))
        if  choice == 1:
            insert_data()
        elif choice == 2:
            update_data()
        elif  choice == 3:
            delete_data()
        elif choice == 4:
            pass
        elif choice == 5 : 
            break
