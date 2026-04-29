# 🎬 Netflix İçerik Tavsiye Sistemi

<div align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Numpy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Netflix-E50914?style=for-the-badge&logo=netflix&logoColor=white" />
</div>

---

Bu proje, Netflix veri seti kullanılarak geliştirilmiş, **İçerik Tabanlı Filtreleme (Content-Based Filtering)** yöntemini temel alan bir öneri sistemidir. Kullanıcıların izlediği veya seçtiği içeriklere anlamsal olarak en yakın olan diğer içerikleri tespit etmek için Doğal Dil İşleme (NLP) teknikleri kullanılmıştır.

## 🚀 Proje Hakkında
Günümüz dijital içerik platformlarında, kullanıcılara kişiselleştirilmiş içerik sunmak büyük bir mühendislik gereksinimidir. Bu proje; film açıklamalarındaki metin verilerini sayısal vektörlere dönüştürerek, benzer içerikleri eşleştiren bir model sunar.

## 🛠️ Teknik Altyapı ve Metodoloji
- **Dil:** Python 3.x
- **Veri İşleme:** Pandas, NumPy
- **NLP (Metin İşleme):** Scikit-learn (TF-IDF Vectorizer)
- **Model:** Cosine Similarity (Kosinüs Benzerliği)
- **Arayüz:** Streamlit
- **Model Kayıt:** Joblib

### İş Akışı:
1. **Veri Temizleme:** Açıklama (description) sütunundaki eksik değerlerin giderilmesi.
2. **Vektörleştirme:** `TF-IDF` ile içerik açıklamalarının sayısal matrise dökülmesi.
3. **Benzerlik Analizi:** `Cosine Similarity` matrisi ile içerikler arası anlamsal bağın kurulması.
4. **Optimizasyon:** Eğitilen modelin `joblib` ile serileştirilerek üretim ortamına hazır hale getirilmesi.

## 📊 Analiz ve Görselleştirme
Proje kapsamında gerçekleştirilen veri analizi aşamaları:
- Netflix kütüphanesindeki tür dağılımı.
- Film açıklamalarında en sık geçen kelimelerin `WordCloud` ile görselleştirilmesi.
- `Sıfır Eğitim Süresi` prensibi ile modelin hızlandırılması (Joblib kullanımı).

## 🚀 Kurulum ve Çalıştırma
Projeyi yerel makinenizde çalıştırmak için:

1. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install -r requirements.txt

 ``` ```

## 👨‍💻 Geliştirici 
**Serdar ÖNAL** | İnşaat Mühendisi & Yapay Zeka Geliştiricisi