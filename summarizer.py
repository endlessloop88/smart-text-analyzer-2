class TextSummarizer:
    @staticmethod
    def summarize(text, sentence_count=2):
        sentences = text.split('.')
        selected_sentences = [s.strip() for s in sentences if s.strip()][:sentence_count]
        return ". ".join(selected_sentences) + "."