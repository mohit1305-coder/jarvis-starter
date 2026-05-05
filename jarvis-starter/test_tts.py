
import pyttsx3
from config import VOICE_RATE, VOICE_ID, VOICE_LANG_HINT

def pick_voice(engine):
    voices = engine.getProperty('voices')
    if VOICE_ID is not None:
        for v in voices:
            if v.id == VOICE_ID:
                return v.id
    if VOICE_LANG_HINT:
        for v in voices:
            name = getattr(v, 'name', '') or ''
            langs = getattr(v, 'languages', []) or []
            if VOICE_LANG_HINT.lower() in name.lower() or any(VOICE_LANG_HINT.lower() in str(l).lower() for l in langs):
                return v.id
    return None

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', VOICE_RATE)
    chosen = pick_voice(engine)
    if chosen:
        engine.setProperty('voice', chosen)
    engine.say(text)
    engine.runAndWait()

if __name__ == "__main__":
    speak("Hello! Your text to speech is working. Let's build Jarvis!")
