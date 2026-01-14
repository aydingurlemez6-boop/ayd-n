import sqlite3
from datetime import datetime
import json
import os

MEMORY_FILE = "memory.json"

def get_db():
    """
    Güvenli bir şekilde SQLite bağlantısı oluşturur.
    """
    return sqlite3.connect("selena_memory.db")

def load_memory():
    """
    Hafızayı JSON dosyasından yükler.
    """
    if not os.path.exists(MEMORY_FILE):
        return {}

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

def save_memory(data):
    """
    Hafızayı JSON dosyasına kaydeder.
    """
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def update_memory(key, value):
    """
    Hafızayı günceller veya yeni bir bilgi ekler.
    """
    memory = load_memory()
    memory[key] = value
    save_memory(memory)

def get_memory(key, default=None):
    """
    Hafızadan bir bilgi alır.
    """
    memory = load_memory()
    return memory.get(key, default)

def save_memory_db(user_input, assistant_response):
    """
    Kullanıcı girdisini ve asistan cevabını hafızaya kaydeder.
    """
    if not should_save_memory(user_input, assistant_response):
        return

    timestamp = datetime.now().isoformat()
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO memory (timestamp, user_input, assistant_response) VALUES (?, ?, ?)',
            (timestamp, user_input, assistant_response)
        )
        conn.commit()

def retrieve_memory_db(limit=10):
    """
    Hafızadan son konuşmaları alır.
    """
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT user_input, assistant_response FROM memory ORDER BY id DESC LIMIT ?', (limit,))
        return cursor.fetchall()

def get_recent_memory(limit=6):
    """
    Son konuşmaları modele uygun formatta döndürür.
    """
    rows = retrieve_memory_db(limit)
    memory = []
    for user, assistant in reversed(rows):
        memory.append(("Kullanıcı", user))
        memory.append(("Selena", assistant))
    return memory

def should_save_memory(user_input, assistant_response):
    """
    Hafızaya kaydedilecek cevapları filtreler.
    """
    blacklist = [
        "bilmiyorum",
        "kontrol etmem gerekiyor",
        "şu anda"
    ]
    return not any(b in assistant_response.lower() for b in blacklist)

def clear_memory_db():
    """
    Hafızayı temizler.
    """
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM memory')
        conn.commit()