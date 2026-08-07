from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
import re

app = FastAPI(title="Akıllı Metin Analiz API", version="2.0")


# Veritabanı bağlantısı ve tablo oluşturma (Yoksa otomatik oluşturur)
def veritabani_kur():
    baglanti = sqlite3.connect("analiz_gecmisi.db")
    cursor = baglanti.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analizler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            metin TEXT,
            karakter_sayisi INTEGER,
            kelime_sayisi INTEGER,
            bulunan_epostalar TEXT,
            bulunan_linkler TEXT
        )
    """)
    baglanti.commit()
    baglanti.close()


# Uygulama ayağa kalkarken veritabanını hazırla
veritabani_kur()


class MetinIstegi(BaseModel):
    metin: str


@app.post("/analiz_et")
def analiz_et(veri: MetinIstegi):
    icerik = veri.metin

    # İstatistikler ve Ayıklamalar
    karakter_sayisi = len(icerik)
    kelime_sayisi = len(icerik.split())
    epostalar = re.findall(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', icerik)
    uzyt_listesi = re.findall(r'https?://(?:www\.)?[\w.-]+\.[a-zA-Z0-9./?&=-]+', icerik)

    # Sonuçları SQLite Veritabanına Kaydetme
    baglanti = sqlite3.connect("analiz_gecmisi.db")
    cursor = baglanti.cursor()
    cursor.execute("""
        INSERT INTO analizler (metin, karakter_sayisi, kelime_sayisi, bulunan_epostalar, bulunan_linkler)
        VALUES (?, ?, ?, ?, ?)
    """, (icerik, karakter_sayisi, kelime_sayisi, ", ".join(epostalar), ", ".join(uzyt_listesi)))
    baglanti.commit()
    baglanti.close()

    return {
        "durum": "Başarılı ve Veritabanına Kaydedildi",
        "karakter_sayisi": karakter_sayisi,
        "kelime_sayisi": kelime_sayisi,
        "bulunan_epostalar": epostalar,
        "bulunan_linkler": uzyt_listesi
    }