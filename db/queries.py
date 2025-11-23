from config import *
def get_information_column():
    colum = input("wich colum do you want")
    cursor.execute(f"select {colum} from courses")
    print(cursor.fetchall())

def get_all_table():
    cursor.execute("select * from courses")
    print(cursor.fetchall())

def get_row_num():
    column = input("Which column do you want to select?:\n")
    row = input("Which line would you like?:\n")
    cursor.execute(f"select * from courses where {column} = {row}")
    print(cursor.fetchall())

def get_row_word():
    column = input("Which column do you want to select?:\n")
    row = input("Which line would you like?:\n")
    cursor.execute(f"select * from courses where {column} like '%{row}%'")
    print(cursor.fetchall())
def cours_max_and_min():
    cursor.execute("SELECT course, COUNT(*) AS num FROM courses GROUP BY course ORDER BY num DESC LIMIT 1")
    print(f"the nax is {cursor.fetchall()}")
    cursor.execute("SELECT course, COUNT(*) AS num FROM courses GROUP BY course ORDER BY num ASC LIMIT 1")
    print(f"the min is {cursor.fetchall()}")

def by_district():
    cursor.execute("SELECT district, COUNT(*) AS num_courses FROM courses GROUP BY district ORDER BY num_courses DESC")
    print(cursor.fetchall())
def you_choich():
    choice =  input("enter a command (only select)\n")
    choice1 = choice.upper()
    if choice1[0] == "S" and choice1[1] == "E":
     try:
      cursor.execute(choice)
      print(cursor.fetchall())
     except:
        print("eror sintaxs")
    else:
        print("only select")

