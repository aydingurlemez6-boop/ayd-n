import datetime
from loguru import logger
import speech_recognition as sr

from ollama_client import build_prompt, ask_ollama
from memory import init_memory, save_memory
from voice import offline_tts

# =====================
# GENEL AYARLAR
# =====================
WAKE_WORD = "selena"

recognizer = sr.Recognizer()
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True

selena_active = False


# =====================
# SES DİNLEME
# =====================
def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.4)
        try:
            audio = recognizer.listen(source)
            text = recognizer.recognize_google(audio, language="tr-TR")
            return text.lower()
        except:
            return None


# =====================
# KOMUT İŞLEME
# =====================
def say_time():
    now = datetime.datetime.now().strftime("%H:%M")
    offline_tts(f"Saat {now}")


def process_command(text: str):
    logger.info(f"Komut: {text}")

    # ---- SABİT KOMUTLAR ----
    if "saat" in text:
        say_time()
        save_memory("user", text)
        save_memory("assistant", f"Saat {datetime.datetime.now().strftime('%H:%M')}")
        return

    if "kapat" in text:
        offline_tts("Görüşürüz Aydın")
        exit()

    # ---- YAPAY ZEKA FALLBACK ----
    prompt = build_prompt(text)
    answer = ask_ollama(prompt)

    offline_tts(answer)
    save_memory("user", text)
    save_memory("assistant", answer)


# =====================
# ANA DÖNGÜ
# =====================
def main():
    global selena_active

    init_memory()
    offline_tts("Selena hazır")

    while True:
        text = listen()
        if not text:
            continue

        logger.info(f"Duyulan: {text}")

        if not selena_active:
            if WAKE_WORD in text:
                selena_active = True
                offline_tts("Dinliyorum")
            continue

        process_command(text)


# =====================
# BAŞLAT
# =====================
if __name__ == "__main__":
    main()
