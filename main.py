import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
import time
import sys
from groq import Groq
from dotenv import load_dotenv
import os


print("SpeechRecognition working")

# =========================
# SPEECH RECOGNITION
# =========================
recognizer = sr.Recognizer()


# =========================
# LOAD ENV VARIABLES
# =========================
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

newsapi = os.getenv("NEWS_API_KEY")


# =========================
# TEXT TO SPEECH ENGINE
# =========================



# =========================
# SPEAK FUNCTION
# =========================
def speak(text):

    print(f"Speaking: {text}")

    engine = pyttsx3.init()
    voices = engine.getProperty('voices')

    engine.setProperty('voice', voices[1].id)

    engine.setProperty('rate', 150)

    engine.setProperty('volume', 1.0)

    engine.say(text)

    engine.runAndWait()

    engine.stop()
# =========================
# AI FUNCTION
# =========================
def askai(question):

    completion = client.chat.completions.create(

        model="llama-3.1-8b-instant",

        messages=[
            {
                "role": "system",
                "content": "Give short voice assistant style answers in 2 or 3 lines only."
            },
            {
                "role": "user",
                "content": question
            }
        ]

    )

    return completion.choices[0].message.content


# =========================
# COMMAND FUNCTION
# =========================
def processcommand(c):

    c = c.lower()

    # OPEN YOUTUBE
    if "open youtube" in c:

        speak("Opening YouTube")

        webbrowser.open("https://www.youtube.com")

    # OPEN GOOGLE
    elif "open google" in c:

        speak("Opening Google")

        webbrowser.open("https://www.google.com")

    # OPEN INSTAGRAM
    elif "open instagram" in c:

        speak("Opening Instagram")

        webbrowser.open("https://www.instagram.com")

    # OPEN SPOTIFY
    elif "open spotify" in c:

        speak("Opening Spotify")

        webbrowser.open("https://open.spotify.com")

    # EXIT
    elif "stop" in c or "exit" in c:

        speak("Goodbye")

        time.sleep(1)

        sys.exit()

    # PLAY MUSIC
    elif c.startswith("play"):

        song = c.replace("play ", "").strip().lower()

        print(f"Song requested: {song}")

        if song in musiclibrary.music:

            speak(f"Playing {song}")

            link = musiclibrary.music[song]

            webbrowser.open(link)

        else:

            speak("Song not found")

    # NEWS
    elif "news" in c:

        speak("Fetching latest news")

        url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"

        r = requests.get(url)

        data = r.json()

        articles = data["articles"]

        for article in articles[:5]:

            title = article["title"]

            print(title)

            speak(title)

    # AI RESPONSE
    else:

        try:

            speak("Thinking")

            response = askai(c)

            print(response)

            speak(response)

        except Exception as e:

            print(f"AI Error: {e}")

            speak("AI is unavailable right now")


# =========================
# MAIN PROGRAM
# =========================
if __name__ == "__main__":

    speak("Initializing Jarvis")

    time.sleep(2)

    while True:

        print("Recognizing...")

        try:

            # =========================
            # LISTEN FOR WAKE WORD
            # =========================
            with sr.Microphone() as source:

                recognizer.energy_threshold = 300

                recognizer.pause_threshold = 0.8

                print("Listening...")

                audio = recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=5
                )

            word = recognizer.recognize_google(audio)

            print(f"Heard: {word}")

            # =========================
            # WAKE WORD DETECTED
            # =========================
            if "jarvis" in word.lower():

                speak("Yes")

                

                print("Jarvis active...")

                # =========================
                # LISTEN FOR COMMAND
                # =========================
                with sr.Microphone() as source:

                    recognizer.energy_threshold = 300

                    recognizer.pause_threshold = 0.8

                    print("Speak your command...")

                    audio = recognizer.listen(
                        source,
                        timeout=10,
                        phrase_time_limit=8
                    )

                command = recognizer.recognize_google(audio)

                print(f"Command: {command}")

                processcommand(command)

        # NO VOICE DETECTED
        except sr.WaitTimeoutError:

            print("No speech detected, trying again...")

            continue

        # AUDIO NOT UNDERSTOOD
        except sr.UnknownValueError:

            print("Could not understand audio")

            continue

        # MANUAL STOP
        except KeyboardInterrupt:

            print("\nJarvis stopped manually")

            break

        # OTHER ERRORS
        except Exception as e:

            print(f"Error: {e}")