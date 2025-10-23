import psycopg2
from schema import bot_db

def connection_db():
    connection = psycopg2.connect(bot_db)
    cursor =connection.cursor()
    return connection ,cursor

# Entering questions and options by the admin

def add_question_grammer_A1(question,option1,option2,option3,correct_option):
    connection , cursor =connection_db()
    cursor.execute("INSERT INTO GrammatikA1(question,option1,option2,option3,correct_option ) VALUES(%s , %s , %s , %s , %s )", (question,option1,option2,option3,correct_option , ))


    connection.commit()
    connection.close()


def add_question_sprechen_A1(question,option1,option2,option3,correct_option):
    connection , cursor =connection_db()
    cursor.execute("INSERT INTO sprechenA1(question,option1,option2,option3,correct_option ) VALUES(%s , %s , %s , %s , %s )", (question,option1,option2,option3,correct_option , ))


    connection.commit()
    connection.close()

def add_question_grammer_A2(question,option1,option2,option3,correct_option):
    connection , cursor =connection_db()
    cursor.execute("INSERT INTO GrammatikA2(question,option1,option2,option3,correct_option ) VALUES(%s , %s , %s , %s , %s )", (question,option1,option2,option3,correct_option , ))


    connection.commit()
    connection.close()


def add_question_sprechen_A2(question,option1,option2,option3,correct_option):
    connection , cursor =connection_db()
    cursor.execute("INSERT INTO sprechenA2(question,option1,option2,option3,correct_option ) VALUES(%s , %s , %s , %s , %s )", (question,option1,option2,option3,correct_option , ))


    connection.commit()
    connection.close()




def get_all_questions_grammer_A1():
    connection , cursor =connection_db()

    cursor.execute("SELECT * FROM GrammatikA1")
    row = cursor.fetchall()
    connection.close()
    return row


def get_all_questions_sprechen_A1():
    connection , cursor =connection_db()

    cursor.execute("SELECT * FROM sprechenA1")
    row = cursor.fetchall()
    connection.close()
    return row


def get_all_questions_grammer_A2():
    connection , cursor =connection_db()

    cursor.execute("SELECT * FROM GrammatikA2")
    row = cursor.fetchall()
    connection.close()
    return row


def get_all_questions_sprechen_A2():
    connection , cursor =connection_db()

    cursor.execute("SELECT * FROM sprechenA2")
    row = cursor.fetchall()
    connection.close()
    return row


def save_result(user_id ,score , total , wrong_details ,users_name  , table_name ):
    connection , cursor =connection_db()
    cursor.execute('INSERT INTO results(user_id ,score ,  total , wrong_details ,users_name ,table_name ) VALUES(%s , %s , %s , %s , %s , %s)' , (user_id ,score , total , wrong_details ,users_name ,table_name ,))


    connection.commit()
    connection.close()



def get_user_results(user_id):
    connection , cursor = connection_db()
    cursor.execute("SELECT score , total , wrong_details FROM results WHERE user_id = %s", (user_id,))
    results = cursor.fetchall()
    connection.close()
    return results       

