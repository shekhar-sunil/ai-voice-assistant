import tkinter as tk
from threading import Thread
from wake_word import start_wake_word

def start_assistant():
    status_label.config(text="Assistant is listening...")
    t = Thread(target=start_wake_word)
    t.daemon = True
    t.start()

window = tk.Tk()
window.title("AI Voice Assistant")
window.geometry("500x350")
window.configure(bg="black")

title = tk.Label(window, text="AI Voice Assistant", font=("Arial",22), fg="cyan", bg="black")
title.pack(pady=20)

status_label = tk.Label(window, text="Assistant is idle", font=("Arial",14), fg="white", bg="black")
status_label.pack(pady=20)

start_button = tk.Button(window, text="Start Assistant", font=("Arial",14), command=start_assistant)
start_button.pack(pady=10)

exit_button = tk.Button(window, text="Exit", font=("Arial",14), command=window.destroy)
exit_button.pack(pady=10)

window.mainloop()