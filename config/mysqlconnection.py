import pymysql.cursors
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

class MySQLConnection:
    def __init__(self):
        # Configuración de la base de datos
        self.connection = pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', 'admin'),
            database=os.getenv('DB_NAME', 'login_db'),
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=True
        )

    def query_db(self, query, data=None):
        with self.connection.cursor() as cursor:
            try:
                query = cursor.mogrify(query, data)
                cursor.execute(query, data)
                if query.lower().find("insert") >= 0:
                    # INSERT queries will return the ID NUMBER of the row inserted
                    self.connection.commit()
                    return cursor.lastrowid
                elif query.lower().find("select") >= 0:
                    # SELECT queries will return the data from the database as a LIST OF DICTIONARIES
                    result = cursor.fetchall()
                    return result
                else:
                    # UPDATE and DELETE queries will return nothing
                    self.connection.commit()
            except Exception as e:
                # If the query fails the method will return FALSE
                print("Something went wrong", e)
                return False
            finally:
                # Close the connection
                self.connection.close()

# This function will be used in an app.py file to create an instance of MySQLConnection
def connectToMySQL(db_name):
    return MySQLConnection()
