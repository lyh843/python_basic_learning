from calendar import c
from pymysql import Connection

conn = Connection(
    host='localhost',
    port=3306,
    user='root',
    password='123456'
)
print(conn.get_server_info())
conn.close()