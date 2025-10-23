import psycopg2
from schema import bot_db
connection = psycopg2.connect(bot_db)
cursor =connection.cursor()

# A1 conversation question table
cursor.execute(
    '''
    INSERT INTO sprechenA1 (question, option1, option2, option3 , correct_option)
VALUES
("Was ist dein Name?" , " 1) Ich bin Maria." , " 2) Mein Name ist Maria. " , " 3) Du bist Maria "  , 2),

("Wie alt bist du?" , " 1)  Ich bin zwanzig Jahre alt." , " 2) Du bist zwanzig Jahre alt. " , " 3) Sie sind zwanzig Jahre alt . "  , 1),

("Woher kommst du?" , " 1)  Ich komme aus dem Deutschland." , " 2) Ich komme aus dem Iran. " , " 3)Ich komme aus USA. "  , 2),

("Er spricht gut Englisch, aber … spreche schlecht Deutsch." , " 1)  er" , " 2) sie " , " 3) ich "  , 3),

("Wo wohnst du?" , " 1) Ich bin in Berlin." , " 2) Ich wohnen in Berlin. " , " 3) Ich wohne in Berlin. "  , 3),

("Wann hast du Geburtstag?" , " 1) Ich Geburtstag habe am ersten Mai." , " 2) Mein Geburtstag ist am ersten Mai.  " , " 3) Du Geburtstag hast am ersten Mai. "  , 2),

("Sie ist meine Schwester. Sie ist …" , " 1) zwölf Jahre alt." , " 2) zwölf Jahren alt. " , " 3) zwölf Jahr alt. "  , 1),

("Wo bist du geboren?" , " 1) Ich bin nach Deutschland geboren " , " 2) Ich bin in Deutschland geboren. " , " 3) Ich bin an Deutschland geboren. "  , 2),

(" wie viel Uhr ist es ?" , " 1) halb zwei " , " 2)  halb drei " , " 3) viertel nach zwei "  , 2),

("Was ist dein Lieblingsessen?" , " 1) Mein Lieblingsessen sind Pitzza ." , " 2) Meine Lieblingsessen ist pitzza" , " 3) Mein Lieblingsessen ist Pitzza"  , 3),

("Wie viele Geschwister hast du?" , " 1) ch habe einem Bruder und einer Schwester." , " 2) Ich habe ein Bruder und eine Schwester." , " 3) Ich habe einen Bruder und eine Schwester. "  , 3),

("Was ist die Hauptstadt von Deutschland?" , " 1) Berlin." , " 2)  Frankfurt." , " 3) München. "  , 1),

("Wann gehst du ins Bett?" , " 1)Ich gehe am 10:00 Uhr ins Bett." , " 2) Ich gehe um 10 Uhr in dem Bett." , " 3) Ich gehe um 10:00 Uhr ins Bett. "  , 3),

("Wie viele Tage hat eine Woche?" , " 1)Sie hat sechs Tage." , " 2) Sie hat sieben Tage." , " 3) Sie hat acht Tage . "  , 2),

("Was machst du beruflich?" , " 1) Ich bin Lehrer. " , " 2)  Ich mache Lehrer. " , " 3)  Ich habe Lehrer. "  , 1),

("Was ist dein Hobby?" , " 1) Mein Hobby sind Fußball spielen. " , " 2) Meine Hobbys ist Fußball spielen. " , " 3) Mein Hobby ist Fußball spielen. "  , 3),

("Wie viele Sprachen sprichst du?" , " 1) Ich spreche zwei Sprache . " , " 2) Ich spreche zwei Sprachen spreche." , " 3)  Ich spreche zwei Sprachen. "  , 3),

("Wie viele Sprachen sprichst du?" , " 1) Ich spreche zwei Sprache . " , " 2) Ich spreche zwei Sprachen spreche." , " 3)  Ich spreche zwei Sprachen. "  , 3);



    '''
)

# Grammar questions table A1
cursor.execute(
    '''
    INSERT INTO GrammatikA1 (question, option1, option2, option3 , correct_option)
VALUES
(" Ihr …..müde" , " 1) bin" , " 2) seid " , " 3) sind "  , 2),

(" Wann stehst du …… Sonntag auf ? ….. neun" , " 1)  um-am " , " 2) am-um" , " 3) am-am "  , 2),

("Du trinkst …… kaffee ." , " 1)  einen " , " 2) einem " , " 3) ein "  , 1),

("Ich gehe in …. Park." , " 1)  der " , " 2) dem " , " 3) den "  , 3),

("Hier wohnt Maria. Wie findest du ………. Garten?" , " 1)  sein " , " 2) ihren " , " 3) ihre "  , 3),

("Liedeke ist ………… nach Österreich gekommen." , " 1)  vor drei Jahren " , " 2) für drei Jahren " , " 3) in drei Jahren "  , 1),

("Martin kommt um 18.23 Uhr an. Kannst du ………. am Bahnhof abholen?" , " 1) sie" , " 2) ihn " , " 3) dich"  , 2),

("Das Buch liegt auf ... Tisch ." , " 1) dem" , " 2) der " , " 3) den"  , 1),

("Er hängt die Lampe über ... Buch ." , " 1) dem" , " 2) der " , " 3) das"  , 3),

("Wir danken ... Lehrer für ... Hilfe ." , " 1) den-der" , " 2) dem-die " , " 3) der-die"  , 2),

("Ich trinke ... Kaffe ohne ... Zucker ." , " 1) mein-der" , " 2) meinen -den" , " 3) meinem-der"  , 2),

("Ich gehe mit ... Freundin ... kino ." , " 1) meiner-im" , " 2) meine-ins" , " 3) meiner-ins"  , 3),

("Otis kann nicht ... nächste Woche warten ." , " 1) bis " , " 2) nach " , " 3) vor "  , 1),

("... 7 Uhr beginnt ... Schule ." , " 1) um-der " , " 2) am-die " , " 3) um-die "  , 3),

("Frauke, Arthur, sind das eure Bücher?-Nein, sie gehören ………. nicht." , " 1) euch" , " 2) ihr " , " 3) uns"  , 3);


    '''
)


# A2 conversation question table
cursor.execute (
    '''
    INSERT INTO sprechenA2 (question, option1, option2, option3 , correct_option)
VALUES
("Wie oft gehst du ins Kino?" , " 1) Ich mag keinen Film." , " 2)  Etwa einmal im Monat. " , " 3) Ich gehe nie zur Schule."  , 2),

("Was ist dir wichtiger – Geld oder Freizeit?" , " 1)  Freizeit ist mir wichtiger als Geld." , " 2) Ich trinke gern Kaffee. " , " 3) Ich mag Geld. "  , 1),

("Wie lange lernst du schon Deutsch?" , " 1) Für immer." , " 2)Seit einem Jahr. " , " 3)in drei jahren "  , 2),

("Was machst du morgens zuerst?" , " 1) Ich spiele Computer." , " 2) Ich gehe ins Kino. " , " 3) Ich stehe auf und frühstücke."  , 3),

("Was isst du normalerweise zum Frühstück?" , " 1) Ich esse gern Tee ." , " 2) Ich esse Brot mit Tee . " , " 3) Meistens esse ich Brot mit Käse und trinke Tee. "  , 3),

("Wie kommst du jeden Tag zur Arbeit oder zur Schule?" , " 1) Ich schlafe lange." , " 2)Ich fahre mit dem Bus.  " , " 3)Ich habe kein Auto. "  , 2),

("Wie oft telefonierst du mit deiner Familie?" , " 1) Fast jeden Tag." , " 2) Ich wohne bei ihnen. " , " 3) Ich esse mit ihnen. "  , 1),

("Was machst du, wenn du krank bist?" , " 1) Ich mache Sport. " , " 2) Ich gehe zum Arzt. " , " 3) Ich gehe einkaufen."  , 2),

(" Was machst du, wenn es regnet?" , " 1)  Ich gehe schwimmen. " , " 2) Ich bleibe zu Hause und sehe fern. " , " 3) Ich gehe in die Sonne. "  , 2),

("Was ist dein Lieblingsessen?" , " 1) Mein Lieblingsessen sind Pitzza ." , " 2) Meine Lieblingsessen ist pitzza" , " 3) Mein Lieblingsessen ist Pitzza"  , 3),

("Wie viele Geschwister hast du?" , " 1) ch habe einem Bruder und einer Schwester." , " 2) Ich habe ein Bruder und eine Schwester." , " 3) Ich habe einen Bruder und eine Schwester. "  , 3),

("Was ist die Hauptstadt von Deutschland?" , " 1) Berlin." , " 2)  Frankfurt." , " 3) München. "  , 1),

("Wann gehst du ins Bett?" , " 1)Ich gehe am 10:00 Uhr ins Bett." , " 2) Ich gehe um 10 Uhr in dem Bett." , " 3) Ich gehe um 10:00 Uhr ins Bett. "  , 3),

("Wie viele Tage hat eine Woche?" , " 1)Sie hat sechs Tage." , " 2) Sie hat sieben Tage." , " 3) Sie hat acht Tage . "  , 2),

("Wie sieht dein Traumhaus aus?" , " 1) Es ist groß, hell und hat einen Garten. " , " 2) Ich habe kein Haus. " , " 3) Ich wohne im Auto. "  , 1),

("Was ist dein Hobby?" , " 1) Mein Hobby sind Fußball spielen. " , " 2) Meine Hobbys ist Fußball spielen. " , " 3) Mein Hobby ist Fußball spielen. "  , 3),

("Wie viele Sprachen sprichst du?" , " 1) Ich spreche zwei Sprache . " , " 2) Ich spreche zwei Sprachen spreche." , " 3)  Ich spreche zwei Sprachen. "  , 3);


    '''
)

# Grammar questions table A2
cursor.execute(
    '''
    INSERT INTO GrammatikA2 (question, option1, option2, option3 , correct_option)
VALUES
("Ich interessiere mich sehr __ Musik." , " 1) über" , " 2)  für " , " 3) an "  , 2),

(" Nach dem Essen gehen wir __ spazieren." , " 1) ins " , " 2) oft" , " 3)  im"  , 2),

("Meine Eltern wohnen seit fünf Jahren __ Berlin." , " 1)  in " , " 2) bei " , " 3) nach "  , 1),

("Wenn das Wetter schön ist, __ wir grillen." , " 1)  sollen " , " 2) mag " , " 3) möchten "  , 3),

("Ich habe keine Zeit, __ ich muss arbeiten." , " 1)  oder " , " 2) dass " , " 3) weil "  , 3),

("Wir haben gestern einen Film __." , " 1) gesehen" , " 2) geseht " , " 3) gesah"  , 1),

("Kannst du mir bitte sagen, wo __ Bahnhof ist?" , " 1) die nächste" , " 2) der nächste " , " 3) das nächste"  , 2),

("Ich bin müde, __ ich gestern spät ins Bett gegangen bin." , " 1) weil" , " 2) dass " , " 3) wenn"  , 1),

("Ich esse gern, __ ich bin hungrig." , " 1) dass" , " 2) oder " , " 3) weil"  , 3),

("Er kann gut schwimmen, __?" , " 1) wann?" , " 2) oder? " , " 3) wo? "  , 2),

("Ich gehe ins Kino, __ ich Zeit habe." , " 1) dass" , " 2) wenn" , " 3) weil"  , 2),

("Das ist der Mann, __ Auto rot ist." , " 1) den " , " 2) deren" , " 3) dessen"  , 3),

("Morgen __ ich meine Eltern besuchen." , " 1) werde " , " 2) wurden " , " 3) wird "  , 1),

("Sie wohnt __ dritten Stock." , " 1) im" , " 2)  in " , " 3) auf"  , 1),

("Ich war gestern __ Arzt." , " 1) im" , " 2)  beim " , " 3) zur"  , 2),

("Wir warten __ den Bus." , " 1) über" , " 2)  an " , " 3) auf"  , 3),

("Er arbeitet __ einer Firma." , " 1) zu" , " 2) nach " , " 3) bei"  , 3);


    '''
)




connection.commit()
connection.close()
