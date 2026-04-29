import pymysql

def conectar():
    return pymysql.connect(
        host="sql3.freesqldatabase.com",
        user="root",
        password="",
        database="dba_tickets",
        cursorclass=pymysql.cursors.DictCursor
    )
