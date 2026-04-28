import pymysql

def conectar():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="dba_tickets",
        cursorclass=pymysql.cursors.DictCursor
    )