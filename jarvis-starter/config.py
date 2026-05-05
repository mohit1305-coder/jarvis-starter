
# -----------------------------
# Configuration for Jarvis
# -----------------------------

# Wake words (say one of these to trigger actions)
WAKE_WORDS = ["jarvis", "zarwesh"]

# Speech settings
VOICE_RATE = 185  # words per minute
VOICE_ID = None   # set to a specific voice id from list_voices.py or leave None
VOICE_LANG_HINT = None  # e.g., "Hindi", "English", "Indian" to try matching by name

# Microphone settings
MIC_DEVICE_INDEX = None  # set an integer from test_stt.py if needed
ENERGY_THRESHOLD = 250   # background noise level (auto-adjust if None)
PAUSE_THRESHOLD = 0.8    # seconds of silence before it stops listening
PHRASE_TIME_LIMIT = 6    # max seconds per utterance

# Recognition language (BCP-47 code; "en-IN" for Indian English, "hi-IN" for Hindi)
RECOGNITION_LANGUAGE = "en-IN"
