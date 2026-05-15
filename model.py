# model.py

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- LOAD DATA ----------------
movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv")

# ---------------- MERGE DATA ----------------
df = pd.merge(ratings, movies, on='movieId')

# ---------------- CREATE USER-ITEM MATRIX ----------------
movie_matrix = df.pivot_table(
    index='userId',
    columns='title',
    values='rating'
)

# ---------------- FILL NaN VALUES ----------------
movie_matrix_filled = movie_matrix.fillna(0)

# ---------------- COSINE SIMILARITY ----------------
similarity = cosine_similarity(movie_matrix_filled.T)

# ---------------- SIMILARITY DATAFRAME ----------------
similarity_df = pd.DataFrame(
    similarity,
    index=movie_matrix.columns,
    columns=movie_matrix.columns
)

# ---------------- RECOMMENDATION FUNCTION ----------------
def recommend_movies(movie_name, num_recommendations=5):

    if movie_name not in similarity_df.columns:
        return ["Movie not found"]

    similar_scores = similarity_df[movie_name]

    recommendations = (
        similar_scores
        .sort_values(ascending=False)
        .drop(movie_name)
        .head(num_recommendations)
    )

    return recommendations.index.tolist()

# ---------------- TOP RATED MOVIES ----------------
top_movies = (
    df.groupby('title')['rating']
    .mean()
    .sort_values(ascending=False)
    .head(10)
)