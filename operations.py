from db_connection import cur_obj, db_con_obj
from student import Student
from marks import Marks

# Add Student
def add_student():
    name = input("Enter Name: ")
    branch = input("Enter Branch: ")
    year = int(input("Enter Year: "))

    student = Student(name, branch, year)

    query = "INSERT INTO students (name, branch, year) VALUES (%s, %s, %s)"
    cur_obj.execute(query, (student.name, student.branch, student.year))

    db_con_obj.commit()
    print("Student Added Successfully!")

# View Students
def view_students():
    cur_obj.execute("SELECT * FROM students")
    for row in cur_obj.fetchall():
        print(row)

# Update Student
def update_student():
    sid = int(input("Enter Student ID: "))
    name = input("Enter New Name if no change enter old name: ")
    new_id=int(input("enter new id: "))

    cur_obj.execute("UPDATE students SET name=%s, student_id=%s WHERE student_id=%s", (name,new_id, sid))
    db_con_obj.commit()
    print("Updated Successfully!")

# Delete Student
def delete_student():
    sid = int(input("Enter Student ID: "))

    cur_obj.execute("DELETE FROM students WHERE student_id=%s", (sid,))
    db_con_obj.commit()
    print("Deleted Successfully!")

# Search Student
def search_student():
    sid = int(input("Enter Student ID: "))

    cur_obj.execute("SELECT * FROM students WHERE student_id=%s", (sid,))
    result = cur_obj.fetchone()

    if result:
        print(result)
    else:
        print("Student Not Found")

# Add Marks
def add_marks():
    sid = int(input("Enter Student ID: "))
    
    s1_name = input("Enter Subject 1 Name: ")
    s1 = int(input("Enter Subject 1 Marks: "))
    
    s2_name = input("Enter Subject 2 Name: ")
    s2 = int(input("Enter Subject 2 Marks: "))
    
    s3_name = input("Enter Subject 3 Name: ")
    s3 = int(input("Enter Subject 3 Marks: "))

    marks = Marks(s1, s2, s3)
    total, percentage, grade = marks.calculate()

    query = """INSERT INTO results 
    (student_id, subject1_name, subject1, subject2_name, subject2, subject3_name, subject3, total, percentage, grade)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""

    cur_obj.execute(query, (sid, s1_name, s1, s2_name, s2, s3_name, s3, total, percentage, grade))
    db_con_obj.commit()

    print("Grade:", grade)
def view_results():
    cur_obj.execute("""
    SELECT s.student_id, s.name, s.branch, s.year,
           r.subject1_name, r.subject1,
           r.subject2_name, r.subject2,
           r.subject3_name, r.subject3,
           r.total, r.percentage, r.grade
    FROM students s
    JOIN results r ON s.student_id = r.student_id
    """)
    for row in cur_obj.fetchall():
        print(row)
