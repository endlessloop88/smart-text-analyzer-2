import json
import logging
from datetime import datetime
import re
import argparse

# Loglama ayarlarını yapılandırıyoruz
logging.basicConfig(
    filename='hata_loglari.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)


def metin_analizi_yap(dosya_yolu):
    try:
        with open(dosya_yolu, 'r', encoding='utf-8') as f:
            icerik = f.read()
    except FileNotFoundError:
        hata_mesaji = f"Hata: '{dosya_yolu}' dosyası bulunamadı!"
        print(hata_mesaji)
        logging.error(hata_mesaji)
        return None
    except UnicodeDecodeError:
        hata_mesaji = f"Hata: '{dosya_yolu}' dosyası UTF-8 formatında okunamadı, karakter kodlaması uyuşmazlığı!"
        print(hata_mesaji)
        logging.error(hata_mesaji)
        return None
    except Exception as e:
        hata_mesaji = f"Beklenmeyen bir hata oluştu: {str(e)}"
        print(hata_mesaji)
        logging.error(hata_mesaji)
        return None

    # Temel İstatistikler
    karakter_sayisi = len(icerik)
    kelime_listesi = icerik.split()
    kelime_sayisi = len(kelime_listesi)
    satir_sayisi = len(icerik.splitlines())

    # Gelişmiş Regex ile Veri Çekme
    epostalar = re.findall(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', icerik)
    uzyt_listesi = re.findall(r'https?://(?:www\.)?[\w.-]+\.[a-zA-Z0-9./?&=-]+', icerik)
    telefonlar = re.findall(r'(?:\+?90|0)?\s*\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{2}[\s.-]?\d{2}', icerik)

    rapor_verisi = {
        "tarih": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "dosya_adi": dosya_yolu,
        "istatistikler": {
            "karakter_sayisi": karakter_sayisi,
            "kelime_sayisi": kelime_sayisi,
            "satir_sayisi": satir_sayisi
        },
        "ayiklanan_veriler": {
            "epostalar": list(set(epostalar)),
            "web_siteleri": list(set(uzyt_listesi)),
            "telefonlar": list(set(telefonlar))
        }
    }

    return rapor_verisi


def raporlari_kaydet(veri):
    try:
        with open("analiz_raporu.json", "w", encoding="utf-8") as f:
            json.dump(veri, f, ensure_ascii=False, indent=4)

        with open("analiz_raporu.txt", "w", encoding="utf-8") as f:
            f.write("=== AKILLI METİN ANALİZ RAPORU ===\n")
            f.write(f"Analiz Edilen Dosya: {veri['dosya_adi']}\n")
            f.write(f"Analiz Tarihi: {veri['tarih']}\n\n")
            f.write("--- İSTATİSTİKLER ---\n")
            f.write(f"Karakter Sayısı: {veri['istatistikler']['karakter_sayisi']}\n")
            f.write(f"Kelime Sayısı: {veri['istatistikler']['kelime_sayisi']}\n")
            f.write(f"Satir Sayısı: {veri['istatistikler']['satir_sayisi']}\n\n")
            f.write("--- BULUNAN VERİLER ---\n")
            f.write(f"E-postalar: {veri['ayiklanan_veriler']['epostalar']}\n")
            f.write(f"Web Siteleri: {veri['ayiklanan_veriler']['web_siteleri']}\n")
            f.write(f"Telefonlar: {veri['ayiklanan_veriler']['telefonlar']}\n")

        print("Analiz başarıyla tamamlandı ve raporlar güncellendi!")
    except Exception as e:
        print(f"Rapor kaydederken hata oluştu: {e}")
        logging.error(f"Rapor kaydetme hatası: {e}")


if __name__ == "__main__":
    # Komut satırı argümanlarını (parametrelerini) ayarlıyoruz
    parser = argparse.ArgumentParser(
        description="Akıllı Metin Analiz Asistanı - Metin dosyalarından veri ayıklar ve istatistik çıkarır.")
    parser.add_argument("dosya", type=str, help="Analiz edilecek metin dosyasının adı veya yolu (Örn: ornek_metin.txt)")

    args = parser.parse_args()

    # Kullanıcının komut satırında belirttiği dosyayı analize gönderiyoruz
    sonuc = metin_analizi_yap(args.dosya)
    if sonuc:
        raporlari_kaydet(sonuc)