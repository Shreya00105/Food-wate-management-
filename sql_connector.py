import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",       # or "127.0.0.1"
    user="root",            # your MySQL username
    password="Shreya_30", # your MySQL password
    database="Food_waste"     # your database name
)

cursor = conn.cursor()
print("Connected to MySQL Database!")

cursor = conn.cursor()
