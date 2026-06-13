import pymysql

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "اكتب_باسورد_الـ_mysql_بتاعك_هنا",
    "database": "my_project_db",

    "cursorclass": pymysql.cursors.DictCursor
}


def get_db_connection():
    connection = pymysql.connect(**DB_CONFIG)
    try:
        yield connection
    finally:
        connection.close()
