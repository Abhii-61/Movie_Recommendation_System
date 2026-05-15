import streamlit as st
import requests
from model import recommend_movies, similarity_df

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>

/* App Background */
.stApp {
    background-color: #141414;
    color: white;
}

/* Main Title */
.title {
    font-size: 55px;
    font-weight: 700;
    color: #E50914;
    margin-bottom: 5px;
    font-family: sans-serif;
}

/* Subtitle */
.subtitle {
    color: #B3B3B3;
    font-size: 18px;
    margin-bottom: 30px;
}

/* Selectbox */
div[data-baseweb="select"] > div {
    background-color: #2b2b2b;
    color: white;
    border: none;
}

/* Button */
.stButton > button {
    background-color: #E50914;
    color: white;
    border: none;
    height: 50px;
    width: 100%;
    border-radius: 5px;
    font-size: 18px;
    font-weight: bold;
}

/* Button Hover */
.stButton > button:hover {
    background-color: #b20710;
    color: white;
}

/* Movie Title */
.movie-name {
    text-align: center;
    font-size: 15px;
    font-weight: 600;
    margin-top: 10px;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown(
    '<div class="title">🎬 MOVIE RECOMMENDATION SYSTEM</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered movie recommendations'
    '</div>',
    unsafe_allow_html=True
)

# ---------------- FETCH POSTER ----------------
def fetch_poster(movie_name):

    api_key = "e2beebf6293a79bf9c1aa2567d3fea5f"

    clean_name = movie_name.split('(')[0].strip()

    url = (
        f"https://api.themoviedb.org/3/search/movie"
        f"?api_key={api_key}&query={clean_name}"
    )

    try:

        response = requests.get(url)
        data = response.json()

        if 'results' in data and len(data['results']) > 0:

            poster_path = data['results'][0].get('poster_path')

            if poster_path:

                return (
                    "https://image.tmdb.org/t/p/w500/"
                    + poster_path
                )

    except:
        return None

    return None

# ---------------- MOVIE LIST ----------------
movie_list = similarity_df.columns.tolist()

selected_movie = st.selectbox(
    "Search Movie",
    movie_list
)

# ---------------- BUTTON ----------------
if st.button("Recommend"):

    recommendations = recommend_movies(selected_movie)

    st.subheader("Recommended Movies")

    cols = st.columns(5)

    for idx, movie in enumerate(recommendations):

        with cols[idx]:

            poster = fetch_poster(movie)

            if poster:
                st.image(poster)

            st.markdown(
                f"<div class='movie-name'>{movie}</div>",
                unsafe_allow_html=True
            )