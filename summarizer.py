import re


class TextSummarizer:
    @staticmethod
    def summarize(text, sentence_count=2):
        # Metni cümlelerine ayıralım
        sentences = re.split(r'(?<=[.!?])\s+', text.strip())

        if len(sentences) <= sentence_count:
            return text  # Metin zaten kısa ise olduğu gibi döndür

        # Basitçe ilk ve en uzun/önemli cümleleri seçme mantığı
        # (İleride gelişmiş skorlama yapılabilir)
        selected_sentences = sentences[:sentence_count]
        return " ".join(selected_sentences)