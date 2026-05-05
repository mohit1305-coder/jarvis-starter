
import datetime
import subprocess
import webbrowser
import urllib.parse

from llm import ask_llm

# Map friendly app names to commands/paths (extend as you like)
APP_MAP = {
    "notepad": ["notepad.exe"],
    "calculator": ["calc.exe"],
}       

def open_app(app_name: str) -> bool:
    app_name = app_name.strip().lower()
    if app_name in APP_MAP:
        try:
            subprocess.Popen(APP_MAP[app_name])
            return True
        except Exception:
            return False
    return False

def open_youtube():
    webbrowser.open("https://www.youtube.com/")

def search_web(query: str):
    q = urllib.parse.quote_plus(query)
    webbrowser.open(f"https://www.google.com/search?q={q}")

def tell_time():
    now = datetime.datetime.now()
    return now.strftime("%I:%M %p")

def tell_date():  
    today = datetime.date.today()
    return today.strftime("%A, %d %B %Y")

def handle_command(command: str, speak) -> bool:
    """Try to handle the command. Return True if handled, else False."""
    text = command.strip().lower()

    # Stop command
    if any(x in text for x in ["stop jarvis", "jarvis stop", "goodbye", "quit", "exit"]):
        speak("Goodbye!")
        raise SystemExit

    # Open YouTube
    if "open youtube" in text:
        speak("Opening YouTube.")
        open_youtube()
        return True
    
    # Open Notepad/Calculator/etc.
    if text.startswith("open "):
        app = text.replace("open ", "", 1).strip()
        if open_app(app):
            speak(f"Opening {app}.")
        else:
            speak(f"Sorry, I couldn't open {app}.")
        return True

    # Search web
    if text.startswith("search for "):
        query = text.replace("search for ", "", 1).strip()
        if query:
            speak(f"Searching for {query}.")
            search_web(query)
        else:
            speak("What should I search for?")
        return True

    if text.startswith("google "):
        query = text.replace("google ", "", 1).strip()
        if query:
            speak(f"Searching for {query}.")
            search_web(query)
        else:
            speak("What should I search for?")
        return True

    # Time & date
    if "time" in text:
        t = tell_time()
        speak(f"The time is {t}.")
        return True

    if "date" in text or "day" in text:
        d = tell_date()
        speak(f"Today is {d}.")
        return True 
    
    # LLM question (pattern: 'answer: <your question>')
    if text.startswith("answer:"):
        q = text.split("answer:", 1)[1].strip()
        if q:
            reply = ask_llm(q)
            speak(reply)
        else:
            speak("What should I answer?")
        return True

    # Unknown
    return False
