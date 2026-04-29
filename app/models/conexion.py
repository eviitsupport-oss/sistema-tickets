import pymysql

def conectar():
    return pymysql.connect(
        host="sql3.freesqldatabase.com",
        user="sql3824854",
        password="cQVsR8GYd1",
        database="sql3824854",
        cursorclass=pymysql.cursors.DictCursor
    )
