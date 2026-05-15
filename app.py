# app.py

import streamlit as st
import requests
from model import recommend_movies, similarity_df, top_movies

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.stButton>button {
    background-color: #E50914;
    color: white;
    border-radius: 8px;
    height: 3em;
    width: 100%;
    font-size: 18px;
}

.stSelectbox {
    color: black;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("🎬 AI Movie Recommendation System")

st.write(
    "Get personalized movie recommendations using "
    "Collaborative Filtering and Machine Learning 🚀"
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("📌 About Project")

st.sidebar.write("""
This project uses:

✅ Collaborative Filtering  
✅ Cosine Similarity  
✅ User-Item Matrix  
✅ Machine Learning  
✅ Streamlit Web App
""")

st.sidebar.subheader("⭐ Top Rated Movies")

for movie in top_movies.index:
    st.sidebar.write(movie)

# ---------------- FETCH POSTER FUNCTION ----------------
def fetch_poster(movie_name):

    api_key = "YOUR_TMDB_API_KEY"

    url = (
        f"https://api.themoviedb.org/3/search/movie"
        f"?api_key={api_key}&query={movie_name}"
    )

    response = requests.get(url)

    data = response.json()

    if data['results']:

        poster_path = data['results'][0]['poster_path']

        if poster_path:

            full_path = (
                "https://image.tmdb.org/t/p/w500/"
                + poster_path
            )

            return full_path

    return None

# ---------------- MOVIE LIST ----------------
movie_list = similarity_df.columns.tolist()

selected_movie = st.selectbox(
    "🔍 Search or Select a Movie",
    movie_list
)

# ---------------- BUTTON ----------------
if st.button("🎯 Recommend Movies"):

    recommendations = recommend_movies(selected_movie)

    st.subheader("🎥 Recommended Movies")

    cols = st.columns(5)

    for idx, movie in enumerate(recommendations):

        with cols[idx]:

            poster = fetch_poster(movie)

            if poster:
                st.image(poster)

            st.write(movie)