print("This is new code running")
import tkinter as tk
from tkinter import scrolledtext
from google import genai
import threading

client = genai.Client(api_key="YOUR API KEY")
model="gemini-2.0-flash"
# Initialize OpenAI client


# Function to generate AI response
import threading

def get_response():
    print("Button clicked")

    user_input = entry.get()
    if user_input.strip() == "":
        return

    chat_area.insert(tk.END, "You: " + user_input + "\n")
    entry.delete(0, tk.END)

    print("Before thread")   # 👈 DEBUG 1

    t = threading.Thread(target=call_api, args=(user_input,))
    print("Thread created")  # 👈 DEBUG 2

    t.start()
    print("Thread started")  # 👈 DEBUG 3


def call_api(user_input):
    print("API function started")

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=user_input
        )
        ai_reply = response.text

    except Exception as e:
        print("ERROR:", e)
        ai_reply = "Error: " + str(e)

    window.after(0, lambda: update_chat(ai_reply))

def update_chat(ai_reply):
    chat_area.insert(tk.END, "AI: " + ai_reply + "\n\n")
    chat_area.see(tk.END)
# GUI Setup
window = tk.Tk()
window.title("AI Chatbot")
window.geometry("500x600")

chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, font=("Arial", 12))
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(window, font=("Arial", 14))
entry.pack(padx=10, pady=10, fill=tk.X)

send_button = tk.Button(window, text="Send", command=get_response)
send_button.pack(pady=5)

window.mainloop()