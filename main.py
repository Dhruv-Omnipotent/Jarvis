import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from client import ask_jarvis


recognizer = sr.Recognizer()  # here the Recognizer is the object of the speech_recognition module which is stored in the variable named as recognizer
engine = pyttsx3.init() # here the engine is the object of the pyttsx3 module which is stored in the variable named as engine
newApi = "pub_f3281d75c7d94bf9827fc8d4860564d8"  # this is the api key for the newsdata.io

def speak(text):  # this is the function to speak the text
    engine.say(text)
    engine.runAndWait() 

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get("https://newsdata.io/api/1/latest?apikey=pub_f3281d75c7d94bf9827fc8d4860564d8&q=electric%20vehicles%20OR%20sustainability&domainurl=news.google.com")
        if r.status_code==200:
            # Parse the json response
            data = r.json()

            # Extract the articles 
            articles = data.get('results',[])

            # Print the headlines
            for article in articles:
                speak(article['title'])
        else:
            speak("sorry, I couldn't able to find any news")
    else:
        # Let open AI handel the request 
        response = ask_jarvis(c)
        print("Jarvis:", response)


if __name__ == "__main__":
    speak("Initializing Jarvis.......")

while True:
    # Listen for the wake word "Jarvis"
    r = sr.Recognizer()
    

# recognize speech using google_speech_recognizer
    try:
        with sr.Microphone() as source: # with 
            print("Listning...")
            audio = r.listen(source, timeout=3, phrase_time_limit=2)
        word = r.recognize_google(audio) 
        if (word.lower()=="jarvis"):
            speak("Yeahh")
            #listen for command
            with sr.Microphone() as source:
                print("Jarvis Active...")
                audio = r.listen(source)
                command = r.recognize_google(audio)  # type: ignore

                processCommand(command)


    except Exception as e:
        print("Error; {0}".format(e))
