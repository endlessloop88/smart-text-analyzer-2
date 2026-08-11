import re

class TextMasker:
    @staticmethod
    def mask_sensitive_data(text):
        # Telefon numarası maskeleme (Basit bir desen)
        text = re.sub(r'\d{10,11}', '[TELEFON_GİZLENDİ]', text)
        # E-posta maskeleme
        text = re.sub(r'\S+@\S+\.\S+', '[EMAIL_GİZLENDİ]', text)
        return text


class DataMasker:
    pass