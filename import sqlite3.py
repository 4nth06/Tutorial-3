import sqlite3

db = sqlite3.connect("students.db")
db.execute("PRAGMA foreign_keys=on")
cursor=db.cursor()

cursor.execute('''CREATE TABLE student (id int primary key, name text, age int)''')

cursor.execute('''CREATE TABLE registered_courses (student_id int,course_id int, foreign key(student_id) REFERENCES student(id))''')

cursor.execute('''CREATE TABLE grades (student_id int, course_id int, grade int, foreign key(student_id) REFERENCES student(id))''')

cursor.execute("INSERT INTO student VALUES (1,'Alice', 20)")
cursor.execute("INSERT INTO grades VALUES (1, 101, 95)")
cursor.execute("INSERT INTO grades VALUES (1, 102, 88)")

cursor.execute("SELECT MAX(grade), course_id, student_id FROM grades")
print(cursor.fetchone() )

cursor.execute("SELECT AVG(grade) FROM grades WHERE student_id = 1")
print(cursor.fetchone())

db.commit()
db.close()