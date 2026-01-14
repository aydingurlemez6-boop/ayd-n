import pyttsx3
import threading

# Global engine (çok önemli)
_tts_engine = None
_tts_lock = threading.Lock()

def initialize_tts():
    global _tts_engine

    if _tts_engine is None:
        engine = pyttsx3.init()
        engine.setProperty("rate", 150)
        engine.setProperty("volume", 1.0)

        # Türkçe destekleyen ses seç (Windows)
        for voice in engine.getProperty("voices"):
            if "tr" in voice.id.lower() or "turkish" in voice.name.lower():
                engine.setProperty("voice", voice.id)
                break

        _tts_engine = engine

    return _tts_engine


def speak(text: str):
    """
    Güvenli ve kesintisiz sesli okuma.
    """
    engine = initialize_tts()

    with _tts_lock:
        engine.stop()
        engine.say(text)
        engine.runAndWait()


def offline_tts(text: str):
    speak(text)


def online_tts(text: str):
    """
    Şu an online TTS yok → güvenli fallback
    """
    offline_tts(text)