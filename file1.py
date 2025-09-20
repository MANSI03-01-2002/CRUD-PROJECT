'''
import mysql.connector

con = mysql.connector.connect(host="localhost",
                              username="root",
                              passwd="Sanskrati(1122)")

if con.is_connected:
    print("connection establised")
else:
    print("connection not establised")
  
'''
'''
import mysql.connector

con = mysql.connector.connect(host="localhost",
                              username="root",
                              passwd="Sanskrati(1122)",
                              database="bookmyshow")

cur=con.cursor()
db=cur.execute("use bookmyshow")#(multiple database)
cur.execute("select*from movies")

for i in cur:
    print(i)
'''
'''
import mysql.connector

con = mysql.connector.connect(host="localhost",
                              username="root",
                              passwd="Sanskrati(1122)",
                              database="bookmyshow")

cur=con.cursor()

title="housefull"
genre="comedy"
date="2024-07-09"
price=230
seat=150

data=(title,genre,date,price,seat)
query="insert into movies(title,genre,release_date,ticket_price,\
seat_avaliable)values(%s ,%s,%s,%s,%s)"
cur.execute(query,data)
con.commit()

# %s is a formet holder
'''
'''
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

insert_data()
'''
# master file
import mysql.connector
import localadmin,localuser

con = mysql.connector.connect(host="localhost",
                              username="root",
                              passwd="Sanskrati(1122)",
                              database="bookmyshow")

cur=con.cursor()


def sign_up():
    role = input("enter role:")
    username = input("enter username:")
    password = input("enter password:")
    data = (username,password,role)
    query = "insert into user (username,password1,role)\
             values ( %s,%s,%s ) "
    cur.execute(query,data)
    con.commit()
    
    
def log_in(role):
    username = input("enter username:")
    password = input("enter password:")
    query = "select * from user where role = %s"
    data = (role,)
    cur.execute(query,data)
    records = cur.fetchall()
    flag  = 0
    for i in records :
        if i[1] == username and i[2] == password :
             print("access granted")
             flag = 1
             if role == "admn" :
                 localadmin.admin_dashboard()
             elif role =="user":
                 localuser.user_dashboard(username)
             break
    if flag == 0:
        print("invalid credential,try again")
    
            
    
    
def menu():
  print("*"*10,"-"*20,"*"*10)
  print("*"*10,"Book My Show","*"*10)
  print("*"*10,"-"*20,"*"*10)
  while True :
    
    print("\n\n\nEnter ")
    print("1 for login as a admin")
    print("2 for login as a user")
    print("3 for sign Up")
    choice = int(input("enter ur choice:"))
    if choice == 1 :
        log_in("admn")
    elif choice == 2:
       log_in("user")
    elif choice == 3:
        sign_up()
  



if __name__ == "__main__":
    menu()




    

    


































    
