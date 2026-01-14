import pyttsx3

_engine = pyttsx3.init()
_engine.setProperty("rate", 150)
_engine.setProperty("volume", 1.0)

def speak_offline(text: str):
    _engine.say(text)
    _engine.runAndWait()