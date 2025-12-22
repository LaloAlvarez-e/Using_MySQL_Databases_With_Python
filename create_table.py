import mysql.connector
print("")
print("================================")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vyldram1!",
    database="mycoursedb"
)

myCursor = mydb.cursor()
print("Connection to MySQL server established.")
print("================================") 
myCursor.execute("CREATE TABLE IF NOT EXISTS students (usr_id INTEGER AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), email VARCHAR(255), age INTEGER(10))")
print("Table created successfully.")
myCursor.execute("SHOW TABLES")
for result in myCursor:
    print(result)
   
print("================================") 
mydb.close()