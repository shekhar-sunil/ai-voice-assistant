import speech_recognition as sr
from main import run_assistant

def start_wake_word():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        recognizer.adjust_for_ambient_noise(source)

        print("Listening for wake word...")

        while True:
            try:
                audio = recognizer.listen(source)
                text = recognizer.recognize_google(audio).lower()

                print("Heard:", text)

                if "assistant" in text:
                    print("Wake word detected!")
                    run_assistant()

            except Exception as e:
                print("Error:", e)