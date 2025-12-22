import mysql.connector
print("")
print("================================")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vyldram1!",
)
print("Connection to MySQL server established.")
myCursor = mydb.cursor()

print("================================")
myCursor.execute("CREATE DATABASE IF NOT EXISTS mycoursedb")
for result in myCursor:
    print(result)
print("Database created successfully.")

print("================================")
myCursor.execute("SHOW DATABASES")
for result in myCursor:
    print(result)
print("Databases listed successfully.")
   
print("================================") 
myCursor.execute("CREATE TABLE IF NOT EXISTS mycoursedb.students (usr_id INTEGER AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), email VARCHAR(255), age INTEGER(10))")
print("Table created successfully.")
myCursor.execute("SHOW TABLES FROM mycoursedb")
for result in myCursor:
    print(result)
   
print("================================") 
mydb.close()