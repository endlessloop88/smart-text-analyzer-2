class SentimentAnalyzer:
    # Pozitif ve negatif kelime sözlükleri (basit ve etkili yaklaşım)
    POSITIVE_WORDS = {
        "harika", "mükemmel", "süper", "güzel", "başarılı", "mutlu",
        "seviyorum", "faydalı", "kolay", "hızlı", "iyi", "en iyi", "muazzam"
    }

    NEGATIVE_WORDS = {
        "kötü", "berbat", "zor", "hatalı", "bozuk", "yavaş",
        "problem", "sorun", "sevmiyorum", "hiç", "zayıf", "başarısız", "korkunç"
    }

    @classmethod
    def analyze(cls, text):
        words = text.lower().split()
        pos_count = sum(1 for word in words if word in cls.POSITIVE_WORDS)
        neg_count = sum(1 for word in words if word in cls.NEGATIVE_WORDS)

        if pos_count > neg_count:
            return "Pozitif 😊"
        elif neg_count > pos_count:
            return "Negatif 😞"
        else:
            return "Nötr 😐"