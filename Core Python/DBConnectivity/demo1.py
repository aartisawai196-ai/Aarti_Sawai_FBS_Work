import mysql.connector as c
con=c.connect(
    host='localhost',
    user='root',
    password='aarti69',
    database='Aug_Sep'
)

# if con.is_connected:
#     print("Done")
# else:
#     print("not done")

cur=con.cursor()
# cur.execute("create database Aug_Sep")
# cur.execute("create table emp(eid int,ename varchar(20))")
# cur.execute("show tables")
# for i in cur:
#     print(i)

# cur.execute("show databases")
# for i in cur:
#     print(i)
# query="insert into emp value(%s,%s)"
# value=(1,"virat")
# cur.execute(query,value)

# cur.execute("insert into emp values(2,'rohit')")
# qur="insert into emp value(%s,%s)"
# val2=[(3,'aarti'),(4,'ashwini'),(5,'bali')]
# cur.executemany(qur,val2)
# con.commit()# dml query ke liye
# print(cur.rowcount,"row is affected")

cur.execute("select * from emp")

for i in cur:
    print(i)

# d=cur.fetchone()#one record
# d=cur.fetchall()#all record fetch karto
# d=cur.fetchmany()#many record gheto

# query="update emp set ename=%s where eid=%s"
# cur.execute(query,('abc',1))
# print(cur.rowcount,"row is affected")
# con.commit()

# q="delete from emp where eid=%s"
# cur.execute(q,(1,))
# print(cur.rowcount,"row is affected")
# con.commit()