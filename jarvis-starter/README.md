
# Jarvis Starter (Voice Assistant) — Step‑by‑Step

This project helps you build a simple Jarvis-like assistant on Windows using Python. Start small, then add features.

> Works best on Windows 10/11 with a microphone. Default voice is system SAPI5 (pyttsx3).

---

## 0) Prerequisites
- Python 3.10+ installed (`python --version`).
- VS Code (optional but recommended).
- A working microphone.

---

## 1) Create a project & virtual environment
```bash
cd path\to\your\projects
python -m venv .venv
# Activate it:
.venv\Scripts\activate
```

---

## 2) Get the starter files
If you downloaded a ZIP, extract it and `cd` into the folder:
```bash
cd jarvis-starter
```

---

## 3) Install dependencies
```bash
pip install -r requirements.txt
```
**If PyAudio fails on Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```
Then re-run:
```bash
pip install -r requirements.txt
```

---

## 4) Test Text-to-Speech
```bash
python test_tts.py
```
You should hear Jarvis speak.

---

## 5) Test Speech Recognition (Microphone)
```bash
python test_stt.py
```
Say something; the recognized text should print in the console.

> If it doesn't hear you: check microphone permissions in Windows Settings → Privacy & security → Microphone.

---

## 6) Run Jarvis
```bash
python main.py
```
Say **“Jarvis open YouTube”** or **“Jarvis what’s the time”**.

**Try these:**
- “Jarvis open notepad”
- “Jarvis search for Galgotias University”
- “Jarvis what’s the date”
- “Jarvis stop”

---

## 7) Add / Edit Commands
Open `commands.py` and add your own under `handle_command(command, speak)`.
Example mapping is shown for Notepad and Calculator.

---

## 8) (Optional) Hindi / Multilingual
`pyttsx3` uses installed Windows voices. To add Hindi, install a Hindi voice in Windows, then in `config.py` set `VOICE_LANG_HINT = "Hindi"` or pick a `VOICE_ID` from `list_voices.py`.

List voices:
```bash
python list_voices.py
```

---

## 9) (Optional) LLM / AI Answers
You can connect any LLM provider (OpenAI, DeepSeek, Gemini, etc.).
- Put your API keys in environment variables.
- Implement the placeholder in `llm.py` (function `ask_llm(prompt)`).
- Then say: “Jarvis answer: what is CPU?”

> The starter does NOT require any LLM to run. Add it later when ready.

---

## 10) Common Fixes
- **Mic not working**: select the right input device (Windows sound settings), then set `MIC_DEVICE_INDEX` in `config.py` (see `test_stt.py` printing device indices).
- **PyAudio install error**: use `pipwin install pyaudio` (Windows).
- **Voice is too fast/slow**: change `VOICE_RATE` in `config.py`.
- **Always listening**: by default it listens continuously but only acts if it hears a wake word (Jarvis/Zarwesh).

---

## File Overview
```
jarvis-starter/
├─ main.py            # Main loop: wake word + routing to commands
├─ commands.py        # Add your commands here
├─ config.py          # Wake words, voice rate, mic settings
├─ llm.py             # (Optional) LLM integration placeholder
├─ test_tts.py        # Quick TTS check
├─ test_stt.py        # Quick STT check + device listing
├─ list_voices.py     # Inspect available TTS voices
├─ requirements.txt
└─ README.md
```

Happy building! 🚀
