from masking import DataMasker

sample_text = "Merhaba, bana ulaşmak için test.user@example.com adresine yazabilir ya da 0555 123 45 67 numarasını arayabilirsiniz."

masked_text = DataMasker.mask_all(sample_text)

print("Orijinal Metin:")
print(sample_text)
print("\nMaskelenmiş Metin:")
print(masked_text)

from word_analyzer import WordAnalyzer

# Örnek daha uzun bir metin üzerinden kelime analizi yapalım
analysis_text = """
Yazılım geliştirme süreçlerinde Python ve Java dilleri oldukça popülerdir. 
Yazılım mühendisleri projelerinde Python kullanarak hızlıca veri analizi yapabilirler. 
Java ise kurumsal projelerde ve büyük sistemlerde sıkça tercih edilir. 
Yazılım dünyasında öğrenmek ve geliştirmek hiç bitmeyen bir süreçtir.
"""

print("\n--- Kelime Sıklığı Analizi ---")
top_words = WordAnalyzer.get_word_frequencies(analysis_text, top_n=3)
for word, count in top_words:
    print(f"Kelime: '{word}' -> Geçiş Sayısı: {count}")

    from sentiment_analyzer import SentimentAnalyzer

    print("\n--- Duygu Analizi ---")
    test_text_1 = "Bu program gerçekten harika ve çok başarılı, bayıldım!"
    test_text_2 = "Çok yavaş çalışıyor ve sürekli hata veriyor, berbat bir deneyim."

    print(f"Metin 1: '{test_text_1}' -> Sonuç: {SentimentAnalyzer.analyze(test_text_1)}")
    print(f"Metin 2: '{test_text_2}' -> Sonuç: {SentimentAnalyzer.analyze(test_text_2)}")

    from summarizer import TextSummarizer

    print("\n--- Otomatik Metin Özeti ---")
    long_text = """
    Yazılım geliştirme, günümüzün en hızlı büyüyen sektörlerinden biridir. 
    Python ve Java gibi diller projelerin omurgasını oluşturur. 
    Ancak başarılı bir yazılımcı olmak sadece dil bilmekle sınırlı değildir; sürekli öğrenmek ve pratik yapmak gerekir.
    """

    summary = TextSummarizer.summarize(long_text, sentence_count=2)
    print(f"Orijinal Metin Uzunluğu: {len(long_text)} karakter")
    print(f"Özet:\n{summary}")