import os
import mysql.connector
from dotenv import load_dotenv
load_dotenv()

connection =mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
cursor = connection.cursor()
def save_history(user_question, generated_sql):
    query = """
    INSERT INTO query_history (user_question, generated_sql)
    VALUES (%s, %s)
    """
    values = (user_question, generated_sql)
    cursor.execute(query, values)
    connection.commit()