yunus ilgün products
# 🚀 Akıllı Metin Analiz API (v2.0)

FastAPI, Regex ve SQLite kullanılarak geliştirilmiş, metin içerisindeki kritik verileri (e-posta, web linkleri, karakter ve kelime sayısı) analiz eden ve sonuçları veritabanına kalıcı olarak kaydeden modern bir RESTful API servisidir.

## 🛠️ Kullanılan Teknolojiler
* **Python 3.10+**
* **FastAPI** (Yüksek performanslı web API çatısı)
* **Pydantic** (Veri doğrulama ve modelleme)
* **Regex / re** (Metin içerisinden desen yakalama)
* **SQLite & DB Browser** (Sunucusuz hafif veri tabanı yönetimi)

---

## ⚙️ Kurulum ve Çalıştırma

Projeyi yerel bilgisayarınızda çalıştırmak için aşağıdaki adımları takip edebilirsiniz:

1. **Repoyu klonlayın:**
   ```bash
   git clone [https://github.com/engineeryunus1988/smart-text-analyzer-2.git](https://github.com/engineeryunus1988/smart-text-analyzer-2.git)
   cd smart-text-analyzer-2 
python -m venv .venv
.venv\Scripts\activate  # Windows için
Gerekli kütüphaneleri yükleyin:

Bash
pip install fastapi uvicorn pydantic
Uygulamayı başlatın:

Bash
uvicorn analgiz_motoru:app --reload
API Dokümantasyonuna (Swagger UI) gidin:
Tarayıcınızı açın ve şu adrese gidin:
http://127.0.0.1:8000/docs

📌 Kullanım Örneği
/analiz_et endpoint'ine gönderilebilecek örnek JSON gövdesi (Request Body):

JSON
{
  "metin": "Merhaba ben Yunus İlgun. E-posta adresim ilguny929@gmail.com ve GitHub profilim [https://github.com/engineeryunus1988](https://github.com/engineeryunus1988)"
}

---

Bu dosyayı ekledikten sonra terminale şu komutları yazarak GitHub'a güncel halini gönderebilirsin:

```bash
git add README.md
git commit -m "Dokümantasyon için README.md dosyası eklendi"
git push origin main
