import re

class DataMasker:
    @staticmethod
    def mask_emails(text):
        # E-posta adreslerini yakalayıp maskeleme regex'i
        email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
        return re.sub(email_pattern, '[E-POSTA_GIZLENDI]', text)

    @staticmethod
    def mask_phones(text):
        # Telefon numaralarını yakalama (çeşitli formatlar için esnek şablon)
        phone_pattern = r'(\+?\d{1,3}[-.\s]?)?(\(?\d{3}\)?[-.\s]?)?\d{3}[-.\s]?\d{2}[-.\s]?\d{2}'
        # Çok kısa eşleşmeleri önlemek için basit bir kontrol ekleyebiliriz
        return re.sub(r'\b(?:\+?90|0)?\s*\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}\b', '[TELEFON_GIZLENDI]', text)

    @classmethod
    def mask_all(cls, text):
        text = cls.mask_emails(text)
        text = cls.mask_phones(text)
        return text