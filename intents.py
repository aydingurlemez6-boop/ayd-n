import webbrowser
from voice import speak_offline

def handle_intent(text: str) -> bool:
    if "youtube" in text:
        query = text.replace("youtube", "").strip()
        speak_offline("YouTube açılıyor")
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        return True

    if "saat" in text:
        from datetime import datetime
        speak_offline(f"Saat {datetime.now().strftime('%H:%M')}")
        return True

    return False