# Book Recommendation System — Collaborative Filtering

A recommendation system project that suggests books based on user reading preferences using collaborative filtering and cosine similarity, with a Streamlit web application for personalized book recommendations.

> **Important:** `similarity.pkl` (817 MB) is excluded from this repo — it exceeds GitHub's 100 MB per-file limit. Run the notebook to regenerate it. Without this file, the Streamlit app cannot return recommendations.

---

## English

### About

This project builds a collaborative filtering book recommendation system using the Books dataset. Book-user interaction data is preprocessed and a cosine similarity matrix is computed across all books. Users can select any book title and receive the top N most similar book recommendations. The Streamlit app serves the recommendations interactively, loading books metadata from `books.pkl`.

### Features

- Collaborative filtering using cosine similarity
- Recommends top N similar books for a given title
- Saved data: `books.csv` (1.49 MB), `books.pkl` (1.5 MB)
- Streamlit web app for interactive book recommendations
- `similarity.pkl` (817 MB) — excluded, must be regenerated

### Dataset

| File | Size | Status |
|---|---|---|
| `books.csv` | 1.49 MB | ✅ Included |
| `books.pkl` | 1.50 MB | ✅ Included |
| `similarity.pkl` | 817 MB | ❌ Excluded (exceeds GitHub limit) |

> Run `Book Recommendation System.ipynb` to regenerate `similarity.pkl`.

### Model Architecture / Tech Stack

```
Books Dataset (user-book interactions)
→ Pivot Table + Normalization
→ Cosine Similarity Matrix (similarity.pkl)
→ Top-N Similar Book Recommendations
```

**Tech Stack:** Python · NumPy · pandas · scikit-learn · Streamlit

### How to Run

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/book-recommendation-system
cd book-recommendation-system

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate the similarity matrix (required — one time only)
jupyter notebook "Book Recommendation System.ipynb"
# Run all cells — this creates similarity.pkl (~817 MB, not tracked by git)

# 4. Launch the app
streamlit run app.py
```

### Project Structure

```
├── Book Recommendation System.ipynb   # Preprocessing + similarity matrix generation
├── app.py                             # Streamlit web app
├── books.csv                          # Raw book dataset (1.49 MB)
├── books.pkl                          # Preprocessed book data (1.5 MB)
├── similarity.pkl                     # ❌ Not tracked — generate via notebook
├── requirements.txt
└── README.md
```

### Requirements

```
numpy
pandas
scikit-learn
streamlit
```

---

## Türkçe

### Hakkında

Bu proje, Kitaplar veri setini kullanarak işbirlikçi filtreleme tabanlı bir kitap öneri sistemi oluşturur. Kitap-kullanıcı etkileşim verileri ön işlenir ve tüm kitaplar genelinde bir kosinüs benzerlik matrisi hesaplanır. Kullanıcılar herhangi bir kitap başlığı seçerek en benzer N kitap önerisini alabilir.

> **Önemli:** `similarity.pkl` (817 MB), GitHub'ın dosya başına 100 MB sınırını aştığından bu repodan hariç tutulmuştur. Yeniden oluşturmak için notebook'u çalıştırın. Bu dosya olmadan Streamlit uygulaması öneri döndüremez.

### Özellikler

- Kosinüs benzerliği kullanarak işbirlikçi filtreleme
- Verilen bir başlık için en benzer N kitabı önerir
- Kaydedilen veriler: `books.csv` (1,49 MB), `books.pkl` (1,5 MB)
- Etkileşimli kitap önerileri için Streamlit web uygulaması
- `similarity.pkl` (817 MB) — hariç tutuldu, yeniden oluşturulmalı

### Veri Seti

| Dosya | Boyut | Durum |
|---|---|---|
| `books.csv` | 1,49 MB | ✅ Dahil |
| `books.pkl` | 1,50 MB | ✅ Dahil |
| `similarity.pkl` | 817 MB | ❌ Hariç tutuldu (GitHub limitini aşıyor) |

> `similarity.pkl` dosyasını yeniden oluşturmak için `Book Recommendation System.ipynb` dosyasını çalıştırın.

### Model Mimarisi / Teknoloji Yığını

```
Kitaplar Veri Seti (kullanıcı-kitap etkileşimleri)
→ Pivot Tablo + Normalizasyon
→ Kosinüs Benzerlik Matrisi (similarity.pkl)
→ En Benzer N Kitap Önerileri
```

**Teknoloji Yığını:** Python · NumPy · pandas · scikit-learn · Streamlit

### Nasıl Çalıştırılır

```bash
# 1. Repoyu klonlayın
git clone https://github.com/YOUR_USERNAME/book-recommendation-system
cd book-recommendation-system

# 2. Bağımlılıkları yükleyin
pip install -r requirements.txt

# 3. Benzerlik matrisini oluşturun (bir kerelik — zorunlu)
jupyter notebook "Book Recommendation System.ipynb"
# Tüm hücreleri çalıştırın — bu similarity.pkl oluşturur (~817 MB, git tarafından takip edilmez)

# 4. Uygulamayı başlatın
streamlit run app.py
```

### Proje Yapısı

```
├── Book Recommendation System.ipynb   # Ön işleme + benzerlik matrisi oluşturma
├── app.py                             # Streamlit web uygulaması
├── books.csv                          # Ham kitap veri seti (1,49 MB)
├── books.pkl                          # İşlenmiş kitap verisi (1,5 MB)
├── similarity.pkl                     # ❌ Takip edilmez — notebook ile oluşturun
├── requirements.txt
└── README.md
```

### Gereksinimler

```
numpy
pandas
scikit-learn
streamlit
```
