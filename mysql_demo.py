import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user ="root",
    password="",
    database="cdmi"
)
# sql = "create database cdmi"
# sql = "create table employee (emp_no int primary key auto_increment, emp_name varchar (50),designation varchar(25),contact bigint,salary int)"
# sql = "insert into employee(emp_name, designation, contact, salary) values ('jani krushn','sales manager',9898989898,25000)"

# sql = "update employee set designation='Manager',salary=35000  where emp_no=2" 
# sql = "select * from employee"
sql = "delete from employee where emp_no=4"
cursor = mydb.cursor()
cursor.execute(sql)
# rows = cursor.fetchall()
# print(rows)
# for row in rows:
#     print(row)
# cursor.execute(sql)
mydb.commit()