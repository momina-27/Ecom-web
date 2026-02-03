import psycopg2

conn = psycopg2.connect(
    host ="turntable.proxy.rlwy.net",
    port= 25912,
    user="postgres",
    password="UmTgYeZWFSNJPrWhEJJzEpnTVaFVMyIn",
    database="railway"
)  

if conn:
    print("Connection successful!")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT
)
""")
conn.commit()
# cursor.execute("INSERT INTO students (id, name, age) VALUES (1,'Momina',21),(2, 'Bob', 22),(3, 'Charlie', 23),(4, 'David', 24),(5, 'Eve', 21)")
# conn.commit()

cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
print(rows)

cursor.execute("UPDATE students SET age = 21 WHERE id = 3")
conn.commit()
print("Record Updated successfully")

cursor.execute("UPDATE students SET age = 22 WHERE id =4")

cursor.execute("DELETE FROM students WHERE id = 5")
conn.commit()
print("Record Deleted Successfully!")

cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
print(rows)

cursor.execute("SELECT age FROM students")


cursor.execute("SELECT * FROM students")
rows = cursor.fetchone()
print(rows)

cursor.execute("SELECT *FROM students WHERE age > 20")
rows = cursor.fetchall()
print(rows) 

cursor.execute("SELECT * FROM students ORDER BY age DESC")
rows = cursor.fetchall()
print(rows)

cursor.execute("SELECT * FROM students LIMIT 2")
rows = cursor.fetchall()
print(rows)

cursor.execute("SELECT * FROM students")
rows = cursor.fetchone()
print(rows)

