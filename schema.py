import psycopg2
from dotenv import load_dotenv
import os
load_dotenv()

bot_db = os.getenv('DATABASE_URL')

def create_tables():

    connection = psycopg2.connect(bot_db)
    cursor = connection.cursor()
    # A1 conversation question table
    cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS sprechenA1  (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        option1 TEXT NOT NULL,
        option2 TEXT NOT NULL,
        option3 TEXT NOT NULL,
        correct_option INTEGER NOT NULL
    )

    '''
    )

        # Grammar questions table A1
    cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS GrammatikA1  (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        option1 TEXT NOT NULL,
        option2 TEXT NOT NULL,
        option3 TEXT NOT NULL,
        correct_option INTEGER NOT NULL
    )

    '''
    )

    
        # جدول سوالات مکالمه A2
    cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS sprechenA2  (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        option1 TEXT NOT NULL,
        option2 TEXT NOT NULL,
        option3 TEXT NOT NULL,
        correct_option INTEGER NOT NULL
    )

    '''
    )
    
        #  جدول سوالات گرامر A2
    cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS GrammatikA2  (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        option1 TEXT NOT NULL,
        option2 TEXT NOT NULL,
        option3 TEXT NOT NULL,
        correct_option INTEGER NOT NULL
    )

    '''
    )

   # Exam result
    cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS results   (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            score INTEGER NOT NULL,
            total INTEGER NOT NULL,
            wrong_details TEXT,
            users_name TEXT ,
            table_name TEXT
            
           
    )

    '''
    )
    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_tables()
    print("Tables created successfully!")









