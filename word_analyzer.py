from collections import Counter
import re


class WordAnalyzer:
    # Türkçe'de en sık geçen ve anlamı olmayan yaygın kelimeler (stop words)
    STOP_WORDS = {
        "ve", "bir", "bu", "da", "de", "için", "ile", "ne", "en", "şu",
        "o", "ama", "fakat", "lakin", "gibi", "kadar", "ki", "hem", "ya",
        "her", "hiç", "daha", "çok", "az", "ara", "arasında", "olarak"
    }

    @classmethod
    def get_word_frequencies(cls, text, top_n=5):
        # Küçük harfe çevir ve sadece kelimeleri (harf gruplarını) seç
        words = re.findall(r'\b[a-zA-ZçğıöşüÇĞİÖŞÜ]{2,}\b', text.lower())

        # Stop words listesindekileri filtrele
        filtered_words = [word for word in words if word not in cls.STOP_WORDS]

        # En çok tekrar edenleri say ve listele
        counter = Counter(filtered_words)
        return counter.most_common(top_n)