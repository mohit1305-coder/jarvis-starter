import speech_recognition as sr
import pyttsx3
import traceback

from config import (
    WAKE_WORDS,
    VOICE_RATE,
    VOICE_ID,
    VOICE_LANG_HINT,
    MIC_DEVICE_INDEX,
    ENERGY_THRESHOLD,
    PAUSE_THRESHOLD,
    PHRASE_TIME_LIMIT,
    RECOGNITION_LANGUAGE,
)
from commands import handle_command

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

def make_speaker():
    engine = pyttsx3.init()
    engine.setProperty('rate', VOICE_RATE)
    chosen = pick_voice(engine)
    if chosen:
        engine.setProperty('voice', chosen)
    def speak(text: str):
        engine.say(text)
        engine.runAndWait()
    return speak

def contains_wake_word(text: str) -> bool:
    t = text.lower()
    return any(w in t for w in WAKE_WORDS)

def strip_wake_word(text: str) -> str:
    t = text.lower()
    for w in WAKE_WORDS:
        if w in t:
            t = t.replace(w, "").strip()
    return t

def listen_once(recognizer: sr.Recognizer, mic: sr.Microphone):
    with mic as source:
        if ENERGY_THRESHOLD is None:
            recognizer.adjust_for_ambient_noise(source, duration=1)
        else:
            recognizer.energy_threshold = ENERGY_THRESHOLD
        recognizer.pause_threshold = PAUSE_THRESHOLD
        audio = recognizer.listen(source, timeout=6, phrase_time_limit=PHRASE_TIME_LIMIT)
    return audio

def recognize_speech(recognizer: sr.Recognizer, audio: sr.AudioData) -> str:
    try:
        text = recognizer.recognize_google(audio, language=RECOGNITION_LANGUAGE)
        return text
    except Exception:
        return ""

def main():
    speak = make_speaker()
    speak("Hello, I am Jarvis. How can I help you?")

    r = sr.Recognizer()
    mic = sr.Microphone(device_index=MIC_DEVICE_INDEX)

    while True:
        try:
            print("Listening...")
            audio = listen_once(r, mic)
            heard = recognize_speech(r, audio)
            if not heard:
                continue
            print("Heard:", heard)

            if not contains_wake_word(heard):
                # ignore non-wake chatter
                continue

            command = strip_wake_word(heard)
            if not command:
                speak("Yes?")
                continue

            handled = handle_command(command, speak)
            if not handled:
                speak("Sorry, I didn't understand that command.")

        except SystemExit:
            break
        except Exception as e:
            print("Error:", e)
            print(traceback.format_exc())
            speak("I hit an error. Check the console.")

if __name__ == "__main__":
    main()