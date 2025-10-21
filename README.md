# 🍎 Meyve Kalori Asistanı (FruitCal Chatbot)

<img src="images/mainpage.png" alt="Meyve Kalori Asistanı Ana Sayfa" width="600"/>

## 📖 Genel Bakış

**Meyve Kalori Asistanı**, kullanıcıların meyvelerin kalori ve besin değerlerini öğrenmesini sağlayan bir **yapay zekâ destekli chatbot** uygulamasıdır.  
Proje, Google Gemini modelini ve TF-IDF tabanlı **RAG (Retrieval-Augmented Generation)** mimarisini birleştirerek çalışır.  
Kullanıcı bir meyve hakkında soru sorduğunda, sistem veri setinden en alakalı bilgiyi bulur ve yalnızca o bağlama dayanarak yanıt üretir.

---

## 🧠 Proje Özellikleri

- **RAG (Retrieval-Augmented Generation)** yaklaşımıyla veri setinden bağlamsal yanıt üretimi
- **Google Gemini 2.0 Flash** modeli ile doğal dil yanıtları
- **TF-IDF ve Cosine Similarity** ile en alakalı içerik seçimi
- **Gradio arayüzü** ile kullanıcı dostu sohbet ekranı
- **.env desteği** ile güvenli API anahtarı yönetimi
- Yerel veya çevrimiçi (Gradio Share) çalıştırma desteği

---

## 🧩 Kullanılan Teknolojiler

| Teknoloji                         | Açıklama                                  |
| --------------------------------- | ----------------------------------------- |
| **Python 3.10+**                  | Geliştirme dili                           |
| **Gradio**                        | Web tabanlı sohbet arayüzü                |
| **Google Generative AI (Gemini)** | Dil modeli                                |
| **scikit-learn**                  | TF-IDF ve cosine similarity hesaplamaları |
| **numpy**                         | Vektör işlemleri                          |
| **python-dotenv**                 | Ortam değişkeni yönetimi                  |

---

## 📂 Proje Yapısı

```bash
📦 meyve-kalori-chatbot
│
├── images/
│   └── mainpage.png          # Uygulama ana sayfa görseli
│
├── meyve-kalori.txt          # Veri seti (meyve adı + kalori bilgileri)
│
├── app.py                    # Ana uygulama dosyası (chatbot mantığı)
│
├── .env                      # API anahtarı (GOOGLE_API_KEY)
│
└── requirements.txt           # Gerekli bağımlılıklar
```

---

## .env Dosyasını Oluşturma

Proje kök dizininde bir `.env` dosyası oluşturun ve aşağıdaki satırı ekleyin:

```
GOOGLE_API_KEY=YOUR_API_KEY_HERE
```

## 🧮 Örnek Veri Seti (`meyve-kalori.txt`)

```text
*Elma:*
Yaklaşık 52 kalori. Yüksek oranda lif ve C vitamini içerir.

*Muz:*
Yaklaşık 89 kalori. Potasyum açısından zengin ve hızlı enerji kaynağıdır.

*Çilek:*
Yaklaşık 32 kalori. Çok düşük kalorilidir ve antioksidan deposudur.

*Portakal:*
Yaklaşık 47 kalori. Özellikle yüksek C vitamini içeriğiyle bağışıklığı destekler.

*Avokado:*
Yaklaşık 160 kalori. Diğer meyvelere göre daha yüksek yağ ve kaloriye sahiptir.

*Üzüm (Siyah):*
Yaklaşık 69 kalori. Cilt ve kalp sağlığı için faydalı resveratrol içerir.
```

---

## 🧠 Çalışma Mantığı

1. Kullanıcının girdiği sorgu **TF-IDF** yöntemiyle vektörleştirilir.
2. Bu vektör, veri setindeki parçalarla **cosine similarity** kullanılarak karşılaştırılır.
3. En yüksek benzerliğe sahip 2 parça seçilir ve **bağlam (context)** olarak Gemini modeline aktarılır.
4. Model yalnızca bu bağlamı kullanarak yanıt üretir.
5. Eğer veri setinde bilgi bulunmazsa:
   > “Üzgünüm, bu meyvenin kalori bilgisi veri setime henüz eklenmedi.”  
   > mesajı döndürülür.

---

## 💻 Gradio Arayüzü

Gradio arayüzü kullanıcıya basit bir sohbet deneyimi sunar:

- **Karanlık tema (Dark Theme)**
- **Örnek sorgular:**
  - “Ayva kalorisini söyle.”
  - “Erik besin değerlerini anlat.”
  - “Avokado kaç kalori?”

---

## 📦 Gerekli Kütüphaneler (`requirements.txt`)

```text
google-generativeai>=0.8.3
gradio==5.49.1
python-dotenv==1.0.1
scikit-learn
numpy
```

---

> “Bilgiye açsan, doğru meyveyi seç!” 🍓
