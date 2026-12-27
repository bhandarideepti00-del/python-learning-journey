"""
Module 5: Recommendation Systems
File 2: Content-Based Recommendation System

Goal:
Recommend movies based on similarity between
their descriptions using TF-IDF and cosine similarity.
"""

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# --------------------------------------------------
# 1. Create a movie dataset
# --------------------------------------------------

# Each movie has a description containing information
# about its genre, story and themes.

data = {
    "Movie": [
        "Inception",
        "Interstellar",
        "The Matrix",
        "The Dark Knight",
        "Titanic",
        "Avatar",
        "Coco",
        "Toy Story"
    ],

    "Description": [
        "Science fiction thriller about dreams, "
        "technology and the human mind",

        "Science fiction adventure about space, "
        "time, planets and human survival",

        "Science fiction action about technology, "
        "artificial intelligence and virtual reality",

        "Action crime thriller about a superhero, "
        "justice and a city",

        "Romantic drama about love, a ship and tragedy",

        "Science fiction adventure about an alien "
        "planet, nature and survival",

        "Animation adventure about family, music "
        "and memories",

        "Animation adventure about toys, friendship "
        "and childhood"
    ]
}

df = pd.DataFrame(data)

print("Movie Dataset:")
print(df)


# --------------------------------------------------
# 2. Convert text into numerical features using TF-IDF
# --------------------------------------------------

# Machine learning algorithms cannot directly
# understand text descriptions.
#
# TF-IDF converts text into numerical vectors.
#
# It gives importance to words based on how often
# they appear in a description and how uncommon
# they are across the entire collection.

vectorizer = TfidfVectorizer(stop_words="english")

tfidf_matrix = vectorizer.fit_transform(df["Description"])

print("\nTF-IDF Matrix Shape:")
print(tfidf_matrix.shape)


# --------------------------------------------------
# 3. Calculate cosine similarity
# --------------------------------------------------

# Cosine similarity measures the similarity
# between two numerical vectors.
#
# A value closer to 1 indicates greater similarity.
# A value closer to 0 indicates less similarity.

similarity_matrix = cosine_similarity(tfidf_matrix)

similarity_df = pd.DataFrame(
    similarity_matrix,
    index=df["Movie"],
    columns=df["Movie"]
)

print("\nMovie Similarity Matrix:")
print(similarity_df.round(2))


# --------------------------------------------------
# 4. Create a recommendation function
# --------------------------------------------------

def recommend_movies(movie_name, number=3):
    """
    Recommend movies similar to the selected movie.

    Parameters:
        movie_name: Name of the movie selected by the user.
        number: Number of recommendations.

    Returns:
        A list of similar movies.
    """

    # Check whether the movie exists in the dataset.
    if movie_name not in df["Movie"].values:
        print("Movie not found in the dataset.")
        return None

    # Find the index of the selected movie.
    movie_index = df.index[
        df["Movie"] == movie_name
    ][0]

    # Get similarity scores for the selected movie.
    similarity_scores = list(
        enumerate(similarity_matrix[movie_index])
    )

    # Sort movies by similarity score.
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Exclude the selected movie itself.
    similarity_scores = [
        item for item in similarity_scores
        if item[0] != movie_index
    ]

    # Select the top recommendations.
    top_movies = similarity_scores[:number]

    print(f"\nMovies similar to '{movie_name}':")

    for index, score in top_movies:

        print(
            f"{df.iloc[index]['Movie']} "
            f"(Similarity: {score:.3f})"
        )


# --------------------------------------------------
# 5. Generate recommendations
# --------------------------------------------------

recommend_movies("Inception", number=3)

recommend_movies("Toy Story", number=3)


# --------------------------------------------------
# 6. Allow the user to select a movie
# --------------------------------------------------

print("\nAvailable Movies:")

for movie in df["Movie"]:
    print("-", movie)

selected_movie = input(
    "\nEnter a movie name to get recommendations: "
).strip()

recommend_movies(selected_movie, number=3)