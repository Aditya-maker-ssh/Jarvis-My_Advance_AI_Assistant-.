
                #HI MYSELF ADITYA SWARUP I WILL GUIDE YOU THROUGH THE ENTIRE PROCESS BY THE HELP OF COMMMENTS

import pyttsx3
import speech_recognition as sr
import openai
import datetime
import wikipedia
import webbrowser
import pywhatkit
import pyjokes
from textblob import TextBlob
import os
import pywhatkit as kit
from PIL import ImageGrab
import logging
logging.basicConfig(level=logging.INFO)

# Set your OpenAI API key
#openai.api_key = ***HI I AM ADITYA I HAVE HIDDEN MY API KEY FOR SAFETY USE YOUR APT KEY HERE***

# HERE I AM INITIALIZING TEXT TO SPEECH ENGINE pyttsx3
engine = pyttsx3.init()
engine.setProperty('rate', 160)
engine.setProperty('volume', 0.9)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def greet():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning aditya Sir,welcome back I am Jarvis, your advanced AI assistant. All system tasks and processes are optimized and will be ready in a few seconds, so sit back, relax, and enjoy your coffee. Come on, Sir, let's work together.")
    elif hour < 18:
        speak("Good afternoon aditya Sir,welcome back it's the second half of the day. How is your day going? I am Jarvis, your advanced AI assistant. All system tasks and processes are optimized and will be ready in a few seconds, so sit back, relax, and enjoy your coffee. Come on, Sir, let's work together.")
    else:
        speak("Good evening aditya sir,welcome back I am Jarvis, your advanced AI assistant. All system tasks and processes are optimized and will be ready in a few seconds, so sit back, relax, and enjoy your coffee. Come on, Sir, let's work together.")

def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Give me Command...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            print("Recognizing...")
            query = recognizer.recognize_google(audio, language="en")
            print(f"You said: {query}")
            return query.lower()
        except Exception as e:
            speak("Sorry Sir, I didn't catch that. Can you say that again?")
            return None

def ask_openai(prompt, model="gpt-3.5-turbo", max_tokens=150, temperature=0.7):
    try:
        # HERE I AM CALLING MY OPENAI API
        response = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature
        )
        # THIS I HAVE DESIGNED FOR AI REPLY
        message = response['choices'][0]['message']['content'].strip()
        return message
    except Exception as e:
        logging.error(f"Error occurred: {e}")
        return "Sorry Sir, I am facing some issues. Just trying to fix it, just a second."



def search_wikipedia(query):
    speak("Searching Sir....")
    try:
        result = wikipedia.summary(query, sentences=2)
        speak(result)
    except wikipedia.exceptions.DisambiguationError as e:
        speak("Sorry Sir, your query is ambiguous. Here are some options: " + str(e.options))
    except wikipedia.exceptions.PageError:
        speak("Sorry Sir, I couldn't find a page for that query.")
    except wikipedia.exceptions.HTTPError:
        speak("Sorry Sir, facing some difficulties.")
    except Exception as e:
        speak("Sorry Sir, unable to fetch this information. Error: " + str(e))


def play_youtube(query):
    video = query.replace("play", "").strip()
    speak(f"Playing {video} on YouTube.")
    pywhatkit.playonyt(video)

def tell_joke():
    joke = pyjokes.get_joke()
    speak(joke)
# Open Notepad
def open_notepad():
    speak("Opening Notepad.")
    os.system("notepad")


def open_word():
    speak("Opening Microsoft Word.")
    os.system("start winword")  

def open_calculator():
    speak("Opening Calculator.")
    os.system("calc")

def open_chrome():
    speak("Opening Google Chrome.")
    os.system("start chrome") 
def show_notify():
    speak("checking for notifications on whatsapp")
    kit.open_web()
    speak("no current notification sir")

def take_screenshot():
    speak("screenshot captured sir")
    screenshot = ImageGrab.grab()
    screenshot_path = os.path.join(os.getcwd(),"screenshot.png")
    screenshot.save(screenshot_path)
    speak("saved as {screenshot_path}.")


def send_whatsapp_message(number, message):
    pywhatkit.sendwhatmsg_instantly(number, message)
    speak("Message sent, Sir.")

def mood_detection(text):
    blob = TextBlob(text)
    sentiment = blob.sentiment.polarity
    if sentiment > 0:
        speak("You seem happy, Sir. I like that.")
    elif sentiment < 0:
        speak("Sir, why are you looking so sad or a bit down? Want to talk with me?")
    else:
        speak("You seem neutral, Sir.")

def main():
    greet()
    while True:
        query = take_command()
        if query:
            if "search" in query:
                search_wikipedia(query.replace("search", "").strip())
            elif "play" in query:
                play_youtube(query)
            elif "jokes" in query:
                tell_joke()
            elif "notepad" in query:
                open_notepad()
            elif "word" in query:
                open_word()
            elif "notification" in query:
                show_notify()
            elif "screenshot" in query:
                take_screenshot()
            elif "system status" in query:
                speak("the system is functioning at optimal capacity sir all the processes are running smoothly and updates are complete you are ready to proceed with any task")
            elif "guess" in query:
                speak("i think you will be going for a trip tommorow as your exam has ended")
            elif "nice" in query:
                speak("thanku sir i am glad to be created by you")
            elif "jarvis" in query:
                speak("yes sir")
            elif "society" in query:
               speak("according to your and my point of view socety is a kingdom of bullshits, Nobaday cares about how you live but pretend to be your very close ones,  sir the realtives are the most dangerous being in society, they always performs formalities ,conclusion stay away from them and focus on your own work")

            elif "calculator" in query:
                open_calculator()
            elif "send message" in query:
                send_whatsapp_message("+919122643586", "Hello Sir, I am Jarvis here,your Advance AI assistant I texted you.")
            elif "detect my mood" in query:
                speak("Tell me how you feel, Sir.")
                text = take_command()
                if text:
                    mood_detection(text)
            elif "information" in query:
                speak("What do you want to know, Sir?")
                question = take_command()
                if question:
                     response = ask_openai(question)
                     speak(response)
            elif "battery" in query:
                speak("there is enough battery to and it will last long")
            elif "gather details" in query:
                speak("what are the basic information about the the person")
                if "name":
                    speak("what is the name sir")
                    name = take_command()
                    speak("gathering details founded the ip addresss ,Scanning the network, founded more details about "+name)
                    speak("this is your brother  sir living in ranchi,jharkhand in India,currently stying at shisu mandir, having friends like divyam and more information are private are saved in info.txt file")                     
 
                    speak("initializing , connecting to the sattelite searching for the victim in the database in ")

            elif "exit" in query or "quit" in query:
                speak("Goodbye, have a great day Sir. See you again.")
                break
if __name__ == "__main__":
    main()      