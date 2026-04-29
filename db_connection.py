import mysql.connector
db_con_obj=mysql.connector.connect(
    host="localhost",
    user="root",
    database="project",
    password="Mahi@2004"
)
cur_obj=db_con_obj.cursor()
print("database connected successfully")