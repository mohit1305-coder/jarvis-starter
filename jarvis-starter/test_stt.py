
import speech_recognition as sr
from config import MIC_DEVICE_INDEX, RECOGNITION_LANGUAGE

r = sr.Recognizer()

# Print available microphones to help pick the correct one
print("Available microphones:")
for i, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"[{i}] {name}")

try:
    with sr.Microphone(device_index=MIC_DEVICE_INDEX) as source:
        r.adjust_for_ambient_noise(source, duration=1)
        print("Say something...")
        audio = r.listen(source, timeout=5, phrase_time_limit=5)
    text = r.recognize_google(audio, language=RECOGNITION_LANGUAGE)
    print("You said:", text)
except Exception as e:
    print("Error:", e)
