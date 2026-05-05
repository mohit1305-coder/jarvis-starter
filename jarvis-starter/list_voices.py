
import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')
for i, v in enumerate(voices):
    print(f"#{i} -> id={v.id} | name={getattr(v, 'name', '')} | lang={getattr(v, 'languages', '')}")
