import sounddevice as sd
import numpy as np
import speech_recognition as sr
from scipy.signal import butter, lfilter

recognizer = sr.Recognizer()
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True

def butter_bandpass(lowcut, highcut, fs, order=5):
    nyquist = 0.5 * fs
    low = lowcut / nyquist
    high = highcut / nyquist
    b, a = butter(order, [low, high], btype='band')
    return b, a

def apply_bandpass_filter(data, lowcut=300.0, highcut=3400.0, fs=16000):
    b, a = butter_bandpass(lowcut, highcut, fs)
    return lfilter(b, a, data)

def adjust_energy_threshold(audio_data, recognizer, dynamic_range=1.5):
    energy = np.mean(np.abs(audio_data))
    recognizer.energy_threshold = max(300, energy * dynamic_range)

def record_audio(duration=3):
    samplerate = 16000

    try:
        audio_data = sd.rec(int(samplerate * duration), samplerate=samplerate, channels=1, dtype='float32')
        sd.wait()

        filtered_audio = apply_bandpass_filter(audio_data.flatten(), fs=samplerate)
        adjust_energy_threshold(filtered_audio, recognizer)

        normalized_audio = filtered_audio / np.max(np.abs(filtered_audio))
        return np.int16(normalized_audio * 32767)
    except Exception as e:
        print("❌ Mikrofon hatası:", e)
        return None

def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=None, phrase_time_limit=None)
            text = recognizer.recognize_google(audio, language="tr-TR")
            return text.lower()
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            print(f"❌ Google API hatası: {e}")
            return None

def listen_for_wake_word():
    while True:
        audio_data = record_audio(duration=2)
        if audio_data is None:
            continue

        try:
            audio = sr.AudioData(audio_data.tobytes(), 16000, 2)
            text = recognizer.recognize_google(audio, language="tr-TR")

            if "selena" in text.lower():
                return
        except sr.UnknownValueError:
            continue
        except sr.RequestError as e:
            continue