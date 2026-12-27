"""
Module 5: Recommendation Systems
File 1: Introduction to Recommendation Systems

Goal:
Understand recommendation systems through a simple
popularity-based movie recommendation example.
"""

import pandas as pd


# --------------------------------------------------
# 1. Create a sample movie dataset
# --------------------------------------------------

# Each movie has:
# - Movie title
# - Genre
# - Number of user ratings
# - Average rating

data = {
    "Movie": [
        "Inception",
        "Interstellar",
        "The Dark Knight",
        "Titanic",
        "The Matrix",
        "Avatar",
        "Coco",
        "Toy Story",
        "Finding Nemo",
        "The Lion King"
    ],

    "Genre": [
        "Sci-Fi",
        "Sci-Fi",
        "Action",
        "Romance",
        "Sci-Fi",
        "Sci-Fi",
        "Animation",
        "Animation",
        "Animation",
        "Animation"
    ],

    "Number_of_Ratings": [
        950, 850, 1100, 900, 800,
        1000, 750, 700, 780, 820
    ],

    "Average_Rating": [
        8.8, 8.6, 9.0, 7.9, 8.7,
        7.8, 8.4, 8.3, 8.2, 8.5
    ]
}

df = pd.DataFrame(data)

print("Movie Dataset:")
print(df)


# --------------------------------------------------
# 2. Popularity-based recommendation
# --------------------------------------------------

# A simple approach is to recommend movies
# with the highest number of ratings.

popular_movies = df.sort_values(
    by="Number_of_Ratings",
    ascending=False
)

print("\nTop 5 Most Popular Movies:")

print(
    popular_movies[
        ["Movie", "Number_of_Ratings", "Average_Rating"]
    ].head(5)
)


# --------------------------------------------------
# 3. Recommend movies based on average rating
# --------------------------------------------------

# This approach ranks movies by their average rating.
# Note: A movie with very few ratings can receive
# a high average, so this is a simple demonstration.

top_rated_movies = df.sort_values(
    by="Average_Rating",
    ascending=False
)

print("\nTop 5 Highest-Rated Movies:")

print(
    top_rated_movies[
        ["Movie", "Average_Rating"]
    ].head(5)
)


# --------------------------------------------------
# 4. Create a simple recommendation function
# --------------------------------------------------

def recommend_popular_movies(dataset, number=5):
    """
    Recommend movies based on their number of ratings.

    Parameters:
        dataset: Movie DataFrame.
        number: Number of movies to recommend.

    Returns:
        The most popular movies.
    """

    recommendations = dataset.sort_values(
        by="Number_of_Ratings",
        ascending=False
    )

    return recommendations[["Movie", "Genre"]].head(number)


# --------------------------------------------------
# 5. Generate recommendations
# --------------------------------------------------

print("\nRecommended Movies:")

recommendations = recommend_popular_movies(df, number=5)

print(recommendations)


# --------------------------------------------------
# 6. Understand different recommendation approaches
# --------------------------------------------------

print("\nTypes of Recommendation Systems:")

print("1. Popularity-Based Recommendation:")
print("   Recommends popular items to users.")

print("\n2. Content-Based Filtering:")
print("   Recommends items similar to items "
      "the user previously liked.")

print("\n3. Collaborative Filtering:")
print("   Recommends items using preferences "
      "or behaviour of similar users.")