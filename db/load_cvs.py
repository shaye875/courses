from config import *

with open("data/courses.csv", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        cursor.execute("insert into courses(institution, city, address, course,district, telephone, email) values (%s,%s,%s,%s,%s,%s,%s)",row)
cnx.commit()
cursor.close()
cnx.close()