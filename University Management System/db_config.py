import pymysql

db_connection = None
mycursor = None
is_connected = False

def connect():
    global db_connection, mycursor, is_connected
    try:
        db_connection = pymysql.connect(
            host='localhost',
            user='root',
            password='Sakib23215821@',
            database='UMS_Backup'
        )
        mycursor = db_connection.cursor()
        is_connected = True
        print("Database connected in db_config.py")
    except Exception as e:
        is_connected = False
        print(f"Database connection failed in db_config.py: {e}")
