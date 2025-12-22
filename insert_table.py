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
myCursor.execute("SHOW TABLES")
for result in myCursor:
    print(result)
   
print("================================") 
insert_query = "INSERT INTO students (name, email, age) VALUES (%s, %s, %s)"
first_student_data = ("John Doe", "john.doe@example.com", 30)

myCursor.execute(insert_query, first_student_data)
mydb.commit()

print("================================") 
student_data = [
    ("Alice Johnson", "alice.johnson@example.com", 22),
    ("Bob Smith", "bob.smith@example.com", 25),
    ("Charlie Brown", "charlie.brown@example.com", 20)
]

myCursor.executemany(insert_query, student_data)
mydb.commit()

print("================================") 
mydb.close()