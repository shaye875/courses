from config import *
from db.queries import get_all_table, get_information_column, get_row_num, get_row_word, cours_max_and_min, by_district, \
    you_choich

while True:
    choich = input("enter 1 for select all,2 for get column,3 get row ech num,4 get row ech word,5 get max and min course,6 get districts,7 you write,8 for exit\n")
    if choich == "1":
        get_all_table()
    elif choich == "2":
        get_information_column()
    elif choich == "3":
        get_row_num()
    elif choich == "4":
        get_row_word()
    elif choich == "5":
        cours_max_and_min()
    elif choich == "6":
        by_district()
    elif choich == "7":
        you_choich()
    elif choich == "8":
        break