import streamlit as st
import pandas as pd
import joblib

# 1. Sayfa Ayarları
st.set_page_config(page_title="Netflix Tavsiye Sistemi", layout="centered")

# 2. Veri ve Modeli Yükleme (Cache ile hızlandırıyoruz)
@st.cache_resource
def load_resources():
    # Joblib ile kaydettiğimiz anahtarları açıyoruz
    cosine_sim = joblib.load('netflix_cosine_sim.joblib')
    data = joblib.load('netflix_processed_data.joblib')
    return cosine_sim, data

# Kaynakları hafızaya al
cosine_sim, data = load_resources()

# 3. Arayüz Tasarımı
st.title("🎬 Netflix İçerik Tavsiye Sistemi")
st.write("Profesyonel içerik keşfi için doğru yerdesiniz.")

# Film seçim kutusu
titles = data['title'].tolist()
selected_movie = st.selectbox("Lütfen bir film/dizi seçin:", titles)

# 4. Tavsiye Algoritması (Joblib'den gelen veriyi kullanıyoruz)
def get_recommendations(title, cosine_sim_matrix, df):
    # Seçilen filmin indeksini bul
    idx = df[df['title'] == title].index[0]
    
    # Benzerlik skorlarını al
    sim_scores = list(enumerate(cosine_sim_matrix[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    
    # İlk 10 öneri
    sim_scores = sim_scores[1:11]
    movie_indices = [i[0] for i in sim_scores]
    
    return df['title'].iloc[movie_indices]

# 5. Buton ve Sonuçlar
if st.button("Tavsiye Et"):
    st.subheader(f"'{selected_movie}' ile benzer içerikler:")
    recommendations = get_recommendations(selected_movie, cosine_sim, data)
    
    for i, movie in enumerate(recommendations, 1):
        st.write(f"{i}. {movie}")

# --- Footer / İmza ---
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center;">
        <p>🏗️ <b>Netflix İçerik Tavsiye Sistemi</b> | Mühendislik Projesi © 2026</p>
        <p><b>Geliştirici:</b> Serdar ÖNAL  |  İnşaat Mühendisi & Yapay Zeka Geliştiricisi | 2026</p>
        <p style="font-size: 0.8em; color: gray;">Veri Bilimi ve İçerik Bazlı Filtreleme Uygulaması</p>
    </div>
    """,
    unsafe_allow_html=True
)
