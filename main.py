from speech_engine import listen, speak
from commands import execute_command

def run_assistant():

    speak("Yes, how can I help?")

    while True:
        command = listen()

        if command:
            print("Command:", command)

            if "exit" in command:
                speak("Goodbye")
                break

            execute_command(command)