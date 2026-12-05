'''
First we will understand how to get Speech Recognized --> TTS ---> gTTS
pip install gTTS
pip install playsound==1.2.2
'''

#Step 1:Text to speech and play the audio directly
'''
import gtts
import playsound
from gtts import gTTS #Google Text To Speech
#text =gTTS("MY name is Lokesh")
#print(text)
#text.save("hello.mp3")

#now we want to change language
text =gTTS("fah fah fah fah fah fah ",lang ='fr',tld='fr')
#text.save("audio.mp3")
playsound.playsound("audio.mp3")
'''
#STEP2: Speech to text STT --->speechrecognition
#pip install Speechrecogination
'''
import speech_recognition as sr
import playsound
from gtts import gTTS

#now we will make use of above module to get microphone as source
def speak():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("HI bro")
        audio=r.listen(source,phrase_time_limit=10)
        #NOW we can give out input
        data=""
        #now we will give our Expection block(try,except)
        try:
            data=r.recognize_google(audio,language="en-us")
            print("you said:"+data)
        except sr.UnknownValueError:
            print("I cannot hear you speak Louder")
        except sr.RequestError as e:
            print("request failed")
        #return data
        tts=gTTS(data)
        tts.save("first.mp3")
        playsound.playsound("first.mp3")
        
speak() #pip install pyaudio
'''
#Based on above TTS and STT we create Functions
#1)Listen ---> Recognize Voice and text will be given as output(STT)
#2)Respond ---> WE use gTTS and playsound to hear voice back(TTS)
#3)Actions for your Assistant --> Converstion,Greetings,Time,
#Open Browser and Open Google maps,send mail to user....

import webbrowser
from gtts import gTTS
import speech_recognition as sr
import playsound
import os
import time
import re #Regular Experssion
import uuid #Universal Unique Identifier....
import smtplib

def listen():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Start Speaking")
        audio=r.listen(source,phrase_time_limit=10)
        #NOW we can give out input
        data=""
        #now we will give our Expection block(try,except)
        try:
            data=r.recognize_google(audio,language="en-us")
            print("you said:"+data)
        except sr.UnknownValueError:
            print("I cannot hear you speak Louder")
        except sr.RequestError as e:
            print("request failed")
        return data

#NOW we will create respond Function
def respond(String):
    print(String)
    tts=gTTS(String)
    tts.save("speech.mp3")
    filename="speech%s.mp3"%str(uuid.uuid4())
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)

#we will strat guiving  actions to it
def jarvis(data):
    """Give your actions"""
    if "how are you" in data:
        listening =True
        respond("I am good")
    elif "what are your plans" in data:
        listening = True
        respond("em vundi tinadum tiragadum podukodum")
    elif "time" in data:
        listening = True
        respond(time.ctime())
    elif "open google" in data.casefold():
        listening = True
        url = "https://www.google.com"
        reg_ex = re.search("open google(.*)",data)
        if reg_ex:
            sub = reg_ex.group(1)
            print(sub)
            url = url + "r/" #rawstrings to map even slashes
        webbrowser.open(url)
        respond("Success")
    elif "locate" in data.casefold():
        listening = True
        webbrowser.open("https://www.google.com/maps/search/"+
                        data.replace("locate",""))
        result = "Located"
        respond("Located {}".format(data.replace("locate","")))
    elif "send mail" in data:
        listening = True
        respond("Whom should I send email to?")
        to = listen()
        edict = {"hello":"bandivenkatasailokesh@gmail.com",
                 "user":"venkatasailokeshbandi@gmail.com"}
        toaddr = edict[to]
        respond("What is the Subject?")
        subject = listen()
        respond("What should I tell that person?")
        message = listen()
        content = "Subject : {}\n\n{}".format(subject,message)
        mail = smtplib.SMTP("smtp.gmail.com",587)
        mail.starttls()
        mail.login("bandivenkatasailokesh@gmail.com","sytu wzjg rxhq cjuv")
        mail.sendmail("bandivenkatasailokesh@gmail.com",toaddr,content)
        mail.close()
        respond("Mail Sent!")
    elif "stop talking" in data:
        listening = False
        respond("okay be clam do not shout take care bye")
    try:
        return listening
    except UnboundLocalError:
        print("Timed Out...")
   
respond("Hello how are you") #First Greeting from Jarvis
listening = True
while listening == True:
    data = listen()
    listening = jarvis(data)

