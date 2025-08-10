import pyttsx3
import speech_recognition as sr
import wikipedia

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice',voices[1].id)

def speak(string):
    #engine = pyttsx3.init()
    engine.say(string)
    engine.runAndWait()

def query():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        audio = r.listen(source)
        text = r.recognize_google(audio)
    return(text)

def search(string):
    return(wikipedia.summary(string))
speak("Welcome Balaji....how can i help you")
while True:
    speak("Anymore Questions.....")
    result = query().lower()
    if "who is balaji" in result:
        print("HE IS MY GOD...")
        speak("HE IS MY GOD...")
    elif "who is god" in result:
        print("According to me who created me is god so my god is BALAJI")
        speak("According to me who created me is god so my god is BALAJI")
    else:
        wiki_result = search(result)
        print(wiki_result)
        speak(wiki_result)

#speak(result)
