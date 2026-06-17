import webbrowser
import datetime
import wikipedia
import pywhatkit
from speech_engine import speak

def execute_command(command):

    if "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {time}")
        print("Time:", time)

    elif "who is" in command:
        person = command.replace("who is", "")
        info = wikipedia.summary(person, 2)
        speak(info)
        print(info)

    elif "play" in command:
        song = command.replace("play", "")
        speak("Playing " + song)
        pywhatkit.playonyt(song)

    
    elif "exit" in command or "stop" in command or "bye" in command:
        speak("Goodbye. Shutting down the assistant.")
        print("Assistant stopped.")
        exit()
    