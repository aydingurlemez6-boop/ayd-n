from loguru import logger
from brain.ollama_client import selena_cevapla
from brain.memory import initialize_memory
from voice.tts import speak
from voice.stt import listen, listen_for_wake_word

def main():
    initialize_memory()

    speak("Hazırım Aydın. Seni dinliyorum.")

    while True:
        # Wake word bekle
        listen_for_wake_word()

        speak("Dinliyorum.")

        while True:
            text = listen()

            if not text:
                continue

            logger.info(f"Kullanıcı: {text}")

            if "kapat" in text:
                speak("Görüşürüz Aydın.")
                return

            cevap = selena_cevapla(text)
            logger.info(f"Selena: {cevap}")
            speak(cevap)

if __name__ == "__main__":
    main()