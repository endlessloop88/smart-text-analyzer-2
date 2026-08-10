import streamlit as st
from masking import DataMasker
from word_analyzer import WordAnalyzer
from sentiment_analyzer import SentimentAnalyzer
from summarizer import TextSummarizer

# Sayfa Yapılandırması
st.set_page_config(page_title="Akıllı Metin Analiz Asistanı", page_icon="📝", layout="centered")

st.title("📝 Akıllı Metin Analiz Asistanı")
st.write(
    "Python ile geliştirdiğimiz modüler metin analiz aracına hoş geldiniz! Metninizi girin ve analizleri anında görüntüleyin.")

# Kullanıcıdan Metin Alma Kutusu
user_text = st.text_area("Analiz edilmesini istediğiniz metni buraya yazın:", height=150,
                         placeholder="E-posta, telefon numarası içeren veya analiz etmek istediğiniz metni buraya yapıştırın...")

if st.button("Analizi Başlat 🚀", type="primary"):
    if not user_text.strip():
        st.warning("Lütfen analiz için geçerli bir metin girin!")
    else:
        st.success("Analiz başarıyla tamamlandı!")

        # Sekmeler veya Bölümler Oluşturma
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🔒 Hassas Veri Maskeleme")
            masked = DataMasker.mask_all(user_text)
            st.code(masked, language="text")

            st.subheader("😊 Duygu Analizi")
            sentiment = SentimentAnalyzer.analyze(user_text)
            st.markdown(f"**Metnin Tonu:** {sentiment}")

        with col2:
            st.subheader("📊 En Sık Geçen Kelimeler")
            top_words = WordAnalyzer.get_word_frequencies(user_text, top_n=3)
            if top_words:
                for word, count in top_words:
                    st.write(f"- **{word}**: {count} kez")
            else:
                st.info("Yeterli kelime bulunamadı.")

            st.subheader("📄 Otomatik Özet")
            summary = TextSummarizer.summarize(user_text, sentence_count=2)
            st.write(summary)