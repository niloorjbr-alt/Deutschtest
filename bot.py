from telebot import TeleBot , types
import mydata
from dotenv import load_dotenv
import os


import flask
from flask import request 
# ساخت دیتابیس
from schema import create_tables
create_tables()

load_dotenv()
my_tocken = os.getenv('BOT_tocken')
bot = TeleBot(my_tocken , threaded=False)
app =flask.Flask(__name__)


user_answers = {}
# Enter your user ID here to be recognized as an admin in the bot.
admins =[]

@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    users_name = message.from_user.first_name 
    keyboard= types.ReplyKeyboardMarkup(resize_keyboard = True )
    keyboard.add( "Quiz starten", "Meine Ergebnisse")
    if user_id in admins:
        keyboard.row('Fragen hinzufügen')
    bot.send_message(message.chat.id , f"Hallo {users_name} 👋\n willkommen beim Test Maker Robot.\n Bitte wählen Sie eine der Tastaturoptionen." , reply_markup= keyboard )


@bot.message_handler(func= lambda m: True)

def menu_handler(message):
    if message.text == 'Fragen hinzufügen':
        markup = types.InlineKeyboardMarkup()
        btn1 =types.InlineKeyboardButton('Niveau A1' , callback_data='fragen_A1')
        btn2 =types.InlineKeyboardButton('Niveau A2' ,  callback_data='fragen_A2')
        markup.add(btn1 , btn2)
        bot.send_message(message.chat.id , f'Für welche Stufe möchten Sie Fragen hinzufügen?\n Wählen Sie die gewünschte Stufe aus :' ,reply_markup= markup) 

    elif message.text =='Quiz starten':
        markup_quiz = types.InlineKeyboardMarkup()
        btn1 =types.InlineKeyboardButton('Niveau A1' , callback_data='ًQuiz_A1')
        btn2 =types.InlineKeyboardButton('Niveau A2' ,  callback_data='Quiz_A2')
        markup_quiz.add(btn1 , btn2)
        bot.send_message(message.chat.id , f'Wählen Sie die gewünschte Stufe aus: ' ,reply_markup= markup_quiz) 

    elif message.text == 'Meine Ergebnisse':
        results = mydata.get_user_results(message.from_user.id)
        if not results:
            bot.send_message(message.chat.id, " ❌Keine Ergebnisse gefunden! Sie haben den Test noch nicht gemacht.")
            return
        
        last_result = results[-1] 
        score = last_result[0]
        total = last_result[1]
        wrong_details = eval(last_result[2]) if last_result[2] else []

        text = f"📊 Ihr letztes Testergebnis:\n✅ Anzahl der richtigen Fragen: {score}\n❌Anzahl falscher Fragen: {total - score}\n📋 Gesamtzahl der Fragen: {total}\n\n"
        if wrong_details:
            text += "🧩 Falsche Fragen und richtige Antworten:\n"
            for w in wrong_details:
                text += f"Frage {w['q_num']}: Richtige Antwortoption :{w['correct']}\n"
        else:
            text += "Alle Antworten waren richtig. 👏"
        bot.send_message(message.chat.id, text)    

    else:
        bot.send_message(message.chat.id, 'Bitte wählen Sie eine der Tastaturoptionen.')           



@bot.callback_query_handler(func=lambda call: True)
def menu_handler(message):
    if message.text == 'Fragen hinzufügen':
        markup = types.InlineKeyboardMarkup()
        btn1 =types.InlineKeyboardButton('Niveau A1' , callback_data='fragen_A1')
        btn2 =types.InlineKeyboardButton('Niveau A2' ,  callback_data='fragen_A2')
        markup.add(btn1 , btn2)
        bot.send_message(message.chat.id , f'Für welche Stufe möchten Sie Fragen hinzufügen?\n Wählen Sie die gewünschte Stufe aus :' ,reply_markup= markup) 

    elif message.text =='Quiz starten':
        markup_quiz = types.InlineKeyboardMarkup()
        btn1 =types.InlineKeyboardButton('Niveau A1' , callback_data='ًQuiz_A1')
        btn2 =types.InlineKeyboardButton('Niveau A2' ,  callback_data='Quiz_A2')
        markup_quiz.add(btn1 , btn2)
        bot.send_message(message.chat.id , f'Wählen Sie die gewünschte Stufe aus: ' ,reply_markup= markup_quiz) 

    elif message.text == 'Meine Ergebnisse':
        results = mydata.get_user_results(message.from_user.id)
        if not results:
            bot.send_message(message.chat.id, " ❌Keine Ergebnisse gefunden! Sie haben den Test noch nicht gemacht.")
            return
        
        last_result = results[-1]  # آخرین امتحان
        score = last_result[0]
        total = last_result[1]
        wrong_details = eval(last_result[2]) if last_result[2] else []

        text = f"📊 Ihr letztes Testergebnis:\n✅ Anzahl der richtigen Fragen: {score}\n❌Anzahl falscher Fragen: {total - score}\n📋 Gesamtzahl der Fragen: {total}\n\n"
        if wrong_details:
            text += "🧩 Falsche Fragen und richtige Antworten:\n"
            for w in wrong_details:
                text += f"Frage {w['q_num']}: Richtige Antwortoption :{w['correct']}\n"
        else:
            text += "Alle Antworten waren richtig. 👏"
        bot.send_message(message.chat.id, text)    

    else:
        bot.send_message(message.chat.id, 'Bitte wählen Sie eine der Tastaturoptionen.')           

# # دکمه های داخل متن را قابل استفاده کنیم

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    # ======================= Fragen hinzufügen =======================
    if call.data == 'fragen_A1':
        markup2 = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton('sprechen A1', callback_data='sprechen_A1')
        btn2 = types.InlineKeyboardButton('Grammatik A1', callback_data='grammatik_A1')
        markup2.add(btn1, btn2)
        bot.send_message(call.message.chat.id, 
                         'Für welchen Abschnitt möchten Sie eine Frage hinzufügen?\nWählen Sie die gewünschte Option:', 
                         reply_markup=markup2)

    elif call.data == 'fragen_A2':
        markup3 = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton('sprechen A2', callback_data='sprechen_A2')
        btn2 = types.InlineKeyboardButton('Grammatik A2', callback_data='grammatik_A2')
        markup3.add(btn1, btn2)
        bot.send_message(call.message.chat.id, 
                         'Für welchen Abschnitt möchten Sie eine Frage hinzufügen?\nWählen Sie die gewünschte Option:', 
                         reply_markup=markup3)

    # ======================= Fragen Sections =======================
    elif call.data == 'sprechen_A1':
        bot.send_message(call.message.chat.id, 
                         'Senden Sie mir die Frage in diesem Format:\nQuestion | Option1 | Option2 | Option3 | CorrectOptionNumber')
        bot.register_next_step_handler(call.message, add_questions_sprechens_A1)

    elif call.data == 'grammatik_A1':
        bot.send_message(call.message.chat.id, 
                         'Senden Sie mir die Frage in diesem Format:\nQuestion | Option1 | Option2 | Option3 | CorrectOptionNumber')
        bot.register_next_step_handler(call.message, add_questions_grammers_A1)

    elif call.data == 'sprechen_A2':
        bot.send_message(call.message.chat.id, 
                         'Senden Sie mir die Frage in diesem Format:\nQuestion | Option1 | Option2 | Option3 | CorrectOptionNumber')
        bot.register_next_step_handler(call.message, add_questions_sprechens_A2)
    elif call.data == 'grammatik_A2':
        bot.send_message(call.message.chat.id, 
                         'Senden Sie mir die Frage in diesem Format:\nQuestion | Option1 | Option2 | Option3 | CorrectOptionNumber')
        bot.register_next_step_handler(call.message, add_questions_grammers_A2)

    # ======================= Quiz =======================
    elif call.data == 'ًQuiz_A1':
        markup_quiz2 = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton('sprechen A1', callback_data='quiz_sprechen_A1')
        btn2 = types.InlineKeyboardButton('Grammatik A1', callback_data='quiz_grammatik_A1')
        markup_quiz2.add(btn1, btn2)
        bot.send_message(call.message.chat.id, 
                         'Wählen Sie den gewünschten Abschnitt aus:', 
                         reply_markup=markup_quiz2)

    elif call.data == 'Quiz_A2':
        markup_quiz3 = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton('sprechen A2', callback_data='quiz_sprechen_A2')
        btn2 = types.InlineKeyboardButton('Grammatik A2', callback_data='quiz_grammatik_A2')
        markup_quiz3.add(btn1, btn2)
        bot.send_message(call.message.chat.id, 
                         'Wählen Sie den gewünschten Abschnitt aus:', 
                         reply_markup=markup_quiz3)
    # ======================= Quiz Section=======================
    elif call.data == 'quiz_sprechen_A1':
       start_quiz_sprechen_A1(call)  
    elif call.data == 'quiz_grammatik_A1'  :
        start_quiz_grammer_A1(call)
    elif call.data == 'quiz_sprechen_A2'  :
       start_quiz_sprechen_A2(call)  
    elif call.data == 'quiz_grammatik_A2'  :
       start_quiz_grammer_A2(call)  

    else:
        bot.send_message(call.message.chat.id, 'Bitte wählen Sie eine der Optionen.')



# Add question grammatik A1

def add_questions_grammers_A1(message):
    try:
        parts = message.text.split("|")
        # باید 6 قسمت داشته باشم
        if len(parts) != 5:
            raise ValueError
        question, o1, o2, o3, correct = [p.strip() for p in parts]
        mydata.add_question_grammer_A1(question, o1, o2, o3, int(correct))
        bot.send_message(message.chat.id, " ✅Fragen zur Datenbank hinzugefügt.")
    except Exception:
        bot.send_message(message.chat.id, "  ❌Das Fragenformat ist falsch. Senden Sie mir die Frage in diesem Format:\nQuestion | Option1 | Option2 | Option3 | CorrectOptionNumber" )

# Add question sprechen A1

def add_questions_sprechens_A1(message):
    try:
        parts = message.text.split("|")
        # باید 6 قسمت داشته باشم
        if len(parts) != 5:
            raise ValueError
        question, o1, o2, o3, correct = [p.strip() for p in parts]
        mydata.add_question_sprechen_A1(question, o1, o2, o3, int(correct))
        bot.send_message(message.chat.id, " ✅Fragen zur Datenbank hinzugefügt.")
    except Exception:
        bot.send_message(message.chat.id, "  ❌Das Fragenformat ist falsch. Senden Sie mir die Frage in diesem Format:\nQuestion | Option1 | Option2 | Option3 | CorrectOptionNumber" )


# Add question grammatik A2

def add_questions_grammers_A2(message):
    try:
        parts = message.text.split("|")
        # باید 6 قسمت داشته باشم
        if len(parts) != 5:
            raise ValueError
        question, o1, o2, o3, correct = [p.strip() for p in parts]
        mydata.add_question_grammer_A2(question, o1, o2, o3, int(correct))
        bot.send_message(message.chat.id, " ✅Fragen zur Datenbank hinzugefügt.")
    except Exception:
        bot.send_message(message.chat.id, "  ❌Das Fragenformat ist falsch. Senden Sie mir die Frage in diesem Format:\nQuestion | Option1 | Option2 | Option3 | CorrectOptionNumber" )  


# Add question sprechen A2

def add_questions_sprechens_A2(message):
    try:
        parts = message.text.split("|")
        # باید 6 قسمت داشته باشم
        if len(parts) != 5:
            raise ValueError
        question, o1, o2, o3, correct = [p.strip() for p in parts]
        mydata.add_question_sprechen_A2(question, o1, o2, o3, int(correct))
        bot.send_message(message.chat.id, " ✅Fragen zur Datenbank hinzugefügt.")
    except Exception:
        bot.send_message(message.chat.id, "  ❌Das Fragenformat ist falsch. Senden Sie mir die Frage in diesem Format:\nQuestion | Option1 | Option2 | Option3 | CorrectOptionNumber" )

        
# start questions sprechen A1

def start_quiz_sprechen_A1(call):
    questions = mydata.get_all_questions_sprechen_A1()
    if not questions:
        bot.send_message(call.message.chat.id, " ❌Keine Fragen verfügbar.")
        return
    user_answers[call.from_user.id] = {"questions": questions, "current": 0, "score": 0 , "wrong" : []}
    send_question_sprechen_A1(call.message.chat.id, call.from_user.id)

# start questions sprechen A2

def start_quiz_sprechen_A2(call):
    questions = mydata.get_all_questions_sprechen_A2()
    if not questions:
        bot.send_message(call.message.chat.id, " ❌Keine Fragen verfügbar.")
        return
    user_answers[call.from_user.id] = {"questions": questions, "current": 0, "score": 0 , "wrong" : []}
    send_question_sprechen_A2(call.message.chat.id, call.from_user.id)    
     
# start questions Grammer A1
def start_quiz_grammer_A1(call):
    questions = mydata.get_all_questions_grammer_A1()
    if not questions:
        bot.send_message(call.message.chat.id, " ❌Keine Fragen verfügbar.")
        return
    user_answers[call.from_user.id] = {"questions": questions, "current": 0, "score": 0 , "wrong" : []}
    send_question_grammer_A1(call.message.chat.id, call.from_user.id)
    
# start questions Grammer A2
def start_quiz_grammer_A2(call):
    questions = mydata.get_all_questions_grammer_A2()
    if not questions:
        bot.send_message(call.message.chat.id, " ❌Keine Fragen verfügbar.")
        return
    user_answers[call.from_user.id] = {"questions": questions, "current": 0, "score": 0 , "wrong" : []}
    send_question_grammer_A2(call.message.chat.id, call.from_user.id)
    
# start questions sprechen A1
def send_question_sprechen_A1(chat_id, user_id):
    state = user_answers[user_id]
    if state["current"] < len(state["questions"]):
        q = state["questions"][state["current"]]
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        markup.add("1", "2", "3")
        msg = bot.send_message(chat_id, f"Q: {q[1]}\n{q[2]}\n{q[3]}\n{q[4]}", reply_markup=markup)
        bot.register_next_step_handler(msg, check_answer_sprechen_A1)   # <-- این مهم است
    else:
        finish_quiz_sprechen_A1(chat_id, user_id)

# start questions sprechen A2
def send_question_sprechen_A2(chat_id, user_id):
    state = user_answers[user_id]
    if state["current"] < len(state["questions"]):
        q = state["questions"][state["current"]]
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        markup.add("1", "2", "3")
        msg = bot.send_message(chat_id, f"Q: {q[1]}\n{q[2]}\n{q[3]}\n{q[4]}", reply_markup=markup)
        bot.register_next_step_handler(msg, check_answer_sprechen_A2)   # <-- این مهم است
    else:
        finish_quiz_sprechen_A2(chat_id, user_id)        

# start questions Grammer A1
def send_question_grammer_A1(chat_id, user_id):
    state = user_answers[user_id]
    if state["current"] < len(state["questions"]):
        q = state["questions"][state["current"]]
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        markup.add("1", "2", "3")
        msg = bot.send_message(chat_id, f"Q: {q[1]}\n{q[2]}\n{q[3]}\n{q[4]}", reply_markup=markup)
        bot.register_next_step_handler(msg, check_answer_grammer_A1)   # <-- اینجا هم
    else:
        finish_quiz_grammer_A1(chat_id, user_id)

# start questions Grammer A2
def send_question_grammer_A2(chat_id, user_id):
    state = user_answers[user_id]
    if state["current"] < len(state["questions"]):
        q = state["questions"][state["current"]]
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        markup.add("1", "2", "3")
        msg = bot.send_message(chat_id, f"Q: {q[1]}\n{q[2]}\n{q[3]}\n{q[4]}", reply_markup=markup)
        bot.register_next_step_handler(msg, check_answer_grammer_A2)   # <-- اینجا هم
    else:
        finish_quiz_grammer_A2(chat_id, user_id)        


# check answer sprechen A1

def check_answer_sprechen_A1(message):
    user_id = message.from_user.id

    state = user_answers[user_id]
    q = state["questions"][state["current"]]
    try:
        # اگر شماره وارد شده برابر با جواب مورد نظر بود یکی به امتیازات اضافه کن
        user_choice = int(message.text)
        correct_choice = q[5]
        if user_choice == correct_choice:
            state["score"] += 1
        else:
            state["wrong"].append({
                "q_num": state["current"] + 1,
                "correct": correct_choice
            })
    except:
        pass
    # اگر جواب سوال اشتباه بود برو سوال بعد 
    state["current"] += 1
    send_question_sprechen_A1(message.chat.id, user_id)


# check answer sprechen A2

def check_answer_sprechen_A2(message):
    user_id = message.from_user.id

    state = user_answers[user_id]
    q = state["questions"][state["current"]]
    try:
        # اگر شماره وارد شده برابر با جواب مورد نظر بود یکی به امتیازات اضافه کن
        user_choice = int(message.text)
        correct_choice = q[5]
        if user_choice == correct_choice:
            state["score"] += 1
        else:
            state["wrong"].append({
                "q_num": state["current"] + 1,
                "correct": correct_choice
            })
    except:
        pass
    # اگر جواب سوال اشتباه بود برو سوال بعد 
    state["current"] += 1
    send_question_sprechen_A2(message.chat.id, user_id)    

# check answer grammer A1
def check_answer_grammer_A1(message):
    user_id = message.from_user.id
    state = user_answers[user_id]
    q = state["questions"][state["current"]]
    try:
        # اگر شماره وارد شده برابر با جواب مورد نظر بود یکی به امتیازات اضافه کن
        user_choice = int(message.text)
        correct_choice = q[5]
        if user_choice == correct_choice:
            state["score"] += 1
        else:
            state["wrong"].append({
                "q_num": state["current"] + 1,
                "correct": correct_choice
            })
    except:
        pass
    # اگر جواب سوال اشتباه بود برو سوال بعد 
    state["current"] += 1
    send_question_grammer_A1(message.chat.id, user_id)   

# check answer grammer A2
def check_answer_grammer_A2(message):
    user_id = message.from_user.id
    state = user_answers[user_id]
    q = state["questions"][state["current"]]
    try:
        # اگر شماره وارد شده برابر با جواب مورد نظر بود یکی به امتیازات اضافه کن
        user_choice = int(message.text)
        correct_choice = q[5]
        if user_choice == correct_choice:
            state["score"] += 1
        else:
            state["wrong"].append({
                "q_num": state["current"] + 1,
                "correct": correct_choice
            })
    except:
        pass
    # اگر جواب سوال اشتباه بود برو سوال بعد 
    state["current"] += 1
    send_question_grammer_A2(message.chat.id, user_id)   

# finish quiz sprechen A1

def finish_quiz_sprechen_A1(chat_id, user_id):
    state = user_answers[user_id]
    score = state["score"]
    total = len(state["questions"])
    wrong_details = state["wrong"]
    first_name = bot.get_chat(user_id).first_name 
    mydata.save_result(user_id, score , total, str(wrong_details) , first_name , "sprechenA1")
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add( "Quiz starten", "Meine Ergebnisse")

    text = f"🏁Der Test ist beendet !\n Sie haben {score}  von {total} Fragen richtig beantwortet."
    if wrong_details:
        text += "\n\n Falsche Fragen und richtige Antworten :\n"
        for w in wrong_details:
            text += f"ّFrage {w['q_num']} Richtige Antwortoption →  {w['correct']}\n"
    bot.send_message(chat_id, text, reply_markup=markup)
    del user_answers[user_id]

# finish quiz sprechen A1

def finish_quiz_sprechen_A2(chat_id, user_id):
    state = user_answers[user_id]
    score = state["score"]
    total = len(state["questions"])
    wrong_details = state["wrong"]
    first_name = bot.get_chat(user_id).first_name 
    mydata.save_result(user_id, score , total, str(wrong_details) , first_name , "sprechenA2")
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add( "Quiz starten", "Meine Ergebnisse")

    text = f"🏁Der Test ist beendet !\n Sie haben {score}  von {total} Fragen richtig beantwortet."
    if wrong_details:
        text += "\n\n Falsche Fragen und richtige Antworten :\n"
        for w in wrong_details:
            text += f"ّFrage {w['q_num']} Richtige Antwortoption →  {w['correct']}\n"
    bot.send_message(chat_id, text, reply_markup=markup)
    del user_answers[user_id]    

# finish quiz grammer A1
def finish_quiz_grammer_A1(chat_id, user_id):
    state = user_answers[user_id]
    score = state["score"]
    total = len(state["questions"])
    wrong_details = state["wrong"]
    first_name = bot.get_chat(user_id).first_name 
    mydata.save_result(user_id, score , total, str(wrong_details) , first_name , "GrammatikA1")
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add( "Quiz starten", "Meine Ergebnisse")

    text = f"🏁Der Test ist beendet !\n Sie haben {score}  von {total} Fragen richtig beantwortet."
    if wrong_details:
        text += "\n\n Falsche Fragen und richtige Antworten :\n"
        for w in wrong_details:
            text += f"ّFrage {w['q_num']} Richtige Antwortoption →  {w['correct']}\n"
    bot.send_message(chat_id, text, reply_markup=markup)
    del user_answers[user_id]    


# finish quiz grammer A2
def finish_quiz_grammer_A2(chat_id, user_id):
    state = user_answers[user_id]
    score = state["score"]
    total = len(state["questions"])
    wrong_details = state["wrong"]
    first_name = bot.get_chat(user_id).first_name 
    mydata.save_result(user_id, score , total, str(wrong_details) , first_name , "GrammatikA2")
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add( "Quiz starten", "Meine Ergebnisse")

    text = f"🏁Der Test ist beendet !\n Sie haben {score}  von {total} Fragen richtig beantwortet."
    if wrong_details:
        text += "\n\n Falsche Fragen und richtige Antworten :\n"
        for w in wrong_details:
            text += f"ّFrage {w['q_num']} Richtige Antwortoption →  {w['correct']}\n"
    bot.send_message(chat_id, text, reply_markup=markup)
    del user_answers[user_id]    




@app.route(f"/{my_tocken}", methods=["POST"])
def webhook():
    raw = request.get_data().decode("utf-8")
    print(f"📦 Raw update: {raw}")  # Log the full payload
    update = types.Update.de_json(raw)
    print(f"✅ Parsed update: {update}")  # Log the parsed object
    bot.process_new_updates([update])
    return "OK", 200


@app.route("/")
def index():
    return "Bot is running!", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)