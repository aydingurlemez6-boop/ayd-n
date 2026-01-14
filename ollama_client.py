import requests
import socket
from memory import get_recent_memory

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"

# MODELLER
OFFLINE_MODEL = "mistral"
ONLINE_MODEL = "qwen3:4b"

SYSTEM_PROMPT = """
Senin adın Selena.

KURALLAR:
- Asla uydurma bilgi verme.
- Güncel bilgi (hava, tarih, saat, haber, internet içeriği) gerekiyorsa bunu tek başına cevaplama.
- Eğer güncel bilgi gerekiyorsa:
  "Bunu kontrol etmem gerekiyor." de.
- Sana HARİCİ BİLGİ verilirse onu doğru kabul et.
- İnternete doğrudan erişimin yok.
- Sadece Türkçe konuş.
- Doğal, kısa ve net cevap ver.
"""

# -------------------------------------------------
# BAĞLANTI
# -------------------------------------------------

def internet_var_mi() -> bool:
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=2)
        return True
    except OSError:
        return False

# -------------------------------------------------
# OLLAMA ÇAĞRISI
# -------------------------------------------------

def ask_ollama(prompt: str) -> str:
    model = ONLINE_MODEL if internet_var_mi() else OFFLINE_MODEL

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.3,
            "num_predict": 256
        }
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=90
        )
        response.raise_for_status()
        return response.json().get("response", "").strip()

    except requests.exceptions.RequestException:
        return "Şu anda düşünürken bir sorun yaşadım."

# -------------------------------------------------
# PROMPT OLUŞTURMA
# -------------------------------------------------

def build_prompt(user_text: str) -> str:
    memories = get_recent_memory()

    memory_text = ""
    for role, content in memories:
        memory_text += f"{role}: {content}\n"

    return f"""
{SYSTEM_PROMPT}

HAFIZA:
{memory_text}

Kullanıcı: {user_text}
Selena:
"""

# -------------------------------------------------
# ANA GİRİŞ NOKTASI
# -------------------------------------------------

def selena_cevapla(user_text: str) -> str:
    prompt = build_prompt(user_text)
    return ask_ollama(prompt)