from db_connection import cur_obj, db_con_obj

# Students table
cur_obj.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    branch VARCHAR(20),
    year INT
)
""")

# Results table
cur_obj.execute("""
CREATE TABLE IF NOT EXISTS results (
    result_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    subject1 INT,
    subject2 INT,
    subject3 INT,
    total INT,
    percentage FLOAT,
    grade VARCHAR(5),
    FOREIGN KEY (student_id) REFERENCES students(student_id)
)
""")
cur_obj.execute("ALTER TABLE results ADD COLUMN subject1_name VARCHAR(50) AFTER student_id")
cur_obj.execute("ALTER TABLE results ADD COLUMN subject2_name VARCHAR(50) AFTER subject1_marks")
cur_obj.execute("ALTER TABLE results ADD COLUMN subject3_name VARCHAR(50) AFTER subject2_marks")
db_con_obj.commit()


db_con_obj.commit()
print("Tables created successfully!")



#   This is the MYSQL WORKBENcH CODE
# create database project;
# use project;
# show tables;
# select * from results;
# select * from students;
# DESCRIBE results;
# ALTER TABLE results ADD COLUMN subject1_name VARCHAR(50) AFTER student_id;
# ALTER TABLE results drop COLUMN subject2 ;
# ALTER TABLE results ADD COLUMN subject3_name VARCHAR(50) ;
# ALTER TABLE results ADD COLUMN subject2_name VARCHAR(50) AFTER subject1;
# ALTER TABLE results drop COLUMN subject2_name;
# ALTER TABLE results drop COLUMN subject3_name;
# ALTER TABLE results add COLUMN subject2 int after subject2_name;
# ALTER TABLE results ADD COLUMN subject3_name VARCHAR(50) AFTER subject2;
# ALTER TABLE results add COLUMN subject3 int after subject3_name;