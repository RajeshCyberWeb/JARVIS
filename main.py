import pyttsx3
import datetime
import random
import webbrowser
import os
from plyer import notification, battery


def speak(text):
    engine = pyttsx3.init()
    # Initialize TTS engine
    engine.setProperty('rate', 150)

    # Set female voice if available
    voices = engine.getProperty('voices')
    for voice in voices:
        if 'female' in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break
    print("Bot:", text)
    engine.say(text)
    engine.runAndWait()

# Utility Functions
def get_time():
    return datetime.datetime.now().strftime("The current time is %I:%M %p")

def get_date():
    return f"Today's date is {datetime.date.today().strftime('%B %d, %Y')}"

def get_day():
    return f"Today is {datetime.datetime.today().strftime('%A')}"

def tell_joke():
    jokes = [
        "Why don’t scientists trust atoms? Because they make up everything.",
        "Why did the math book look sad? Because it had too many problems.",
        "What do you call fake spaghetti? An impasta.",
        "Why don’t programmers like nature? It has too many bugs."
    ]
    return random.choice(jokes)

def motivate():
    quotes = [
        "Believe in yourself and all that you are.",
        "You are capable of amazing things.",
        "Don’t watch the clock; do what it does. Keep going.",
        "The harder you work for something, the greater you’ll feel when you achieve it."
    ]
    return random.choice(quotes)

# Web and System Functions
def open_website(command):
    websites = {
        "youtube": "https://www.youtube.com",
        "google": "https://www.google.com",
        "gmail": "https://mail.google.com",
        "stack overflow": "https://stackoverflow.com",
        "github": "https://github.com",
        "wikipedia":"https://www.wikipedia.org/",
        "whatsapp":"https://www.whatsapp.com/",
        "instagram":"https://www.instagram.com/"
    
    }
    for key in websites:
        if key in command:
            webbrowser.open(websites[key])
            speak(f"Opening {key}")
            return

    if "open" in command:
        words = command.split()
        if len(words) > 1:
            site = words[-1].replace(".", "")
            webbrowser.open(f"https://www.{site}.com")
            speak(f"Opening {site}")
        else:
            speak("Please specify a website to open.")
    else:
        speak("I can't recognize that website.")

def show_notification(title="Reminder", message="This is a system notification."):
    notification.notify(title=title, message=message, timeout=5)
    speak("Notification sent.")

def get_battery_status():
    try:
        percent = battery.status['percentage']
        charging = "charging" if battery.status['isCharging'] else "not charging"
        return f"Battery is at {percent}% and is {charging}."
    except:
        return "Battery status is not available on this device."

def open_explorer(path="C:/"):
    try:
        os.startfile(path)
        speak(f"Opening file explorer at {path}")
    except:
        speak("Unable to open the path.")

# Chatbot loop
def chatbot():
    speak("Hi! I'm your JARVIS. Ask me anything — time, date, jokes, or open websites.")
    while True:
        user_input = input("You: ").lower()
        if "time" in user_input:
            speak(get_time())
        elif "date" in user_input:
            speak(get_date())
        elif "day" in user_input:
            speak(get_day())
        elif "joke" in user_input:
            speak(tell_joke())
        elif "motivate" in user_input or "quote" in user_input:
            speak(motivate())
        elif "hello" in user_input or "hi" in user_input:
            speak("Hello! How can I help you today?")
        elif "your name" in user_input:
            speak("I am your friendly Python chatbot.")
        elif "open" in user_input:
            open_website(user_input)
        elif "notify" in user_input or "remind" in user_input:
            show_notification("Reminder", "This is your chatbot speaking.")
        elif "battery" in user_input:
            speak(get_battery_status())
        elif "explorer" in user_input or "open folder" in user_input:
            open_explorer()
        elif "exit" in user_input or "quit" in user_input:
            speak("Goodbye! Have a great day!")
            break
        else:
            speak("Sorry, I didn't understand that. Try asking for time, a joke, or say open YouTube.")

if __name__ == "__main__":
        chatbot()
