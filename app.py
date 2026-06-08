import streamlit as st
import pickle
import os

st.title("📚 Book Recommendation System")

if not os.path.exists('similarity.pkl'):
    st.error(
        "**similarity.pkl not found.**\n\n"
        "Run `Book Recommendation System.ipynb` first to generate the similarity matrix, "
        "then restart the app."
    )
    st.stop()

@st.cache_resource
def load_data():
    df = pickle.load(open('books.pkl', 'rb'))
    similarity = pickle.load(open('similarity.pkl', 'rb'))
    return df, similarity

df, similarity = load_data()

def recommend(book_title):
    book_title = book_title.lower().strip()
    matches = df[df['title'].str.lower().str.contains(book_title, na=False)]
    if matches.empty:
        return None
    index = matches.index[0]
    distances = list(enumerate(similarity[index]))
    book_list = sorted(distances, key=lambda x: x[1], reverse=True)[1:6]
    return [df.iloc[i[0]].title for i in book_list]

book_input = st.text_input("Enter a book title (or part of it):")

if st.button("Recommend"):
    if not book_input:
        st.warning("Please enter a book title.")
    else:
        recommendations = recommend(book_input)
        if recommendations is None:
            st.error(f'No books found matching "{book_input}". Try a different title or keyword.')
        else:
            st.subheader("Recommended Books:")
            for book in recommendations:
                st.write("📖", book)
