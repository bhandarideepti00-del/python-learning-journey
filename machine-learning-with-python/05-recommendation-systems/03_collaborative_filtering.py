"""
Module 5: Recommendation Systems
File 3: Collaborative Filtering

Goal:
Understand user-based and item-based collaborative
filtering using a movie rating dataset.
"""

import pandas as pd
import numpy as np

from sklearn.metrics.pairwise import cosine_similarity


# --------------------------------------------------
# 1. Create a user-movie rating dataset
# --------------------------------------------------

# Each row represents a user.
# Each column represents a movie.
#
# Rating values range from 1 to 5.
# A zero means the user has not rated the movie.

ratings = {
    "Inception": [
        5, 5, 0, 4, 0, 5
    ],

    "Interstellar": [
        5, 4, 0, 5, 0, 4
    ],

    "The Matrix": [
        4, 5, 0, 0, 0, 5
    ],

    "Titanic": [
        0, 0, 5, 4, 5, 0
    ],

    "Avatar": [
        0, 0, 4, 5, 4, 0
    ],

    "Coco": [
        0, 0, 5, 0, 5, 0
    ]
}

df = pd.DataFrame(
    ratings,
    index=[
        "User_1",
        "User_2",
        "User_3",
        "User_4",
        "User_5",
        "User_6"
    ]
)

print("User-Movie Rating Matrix:")
print(df)


# --------------------------------------------------
# 2. User-Based Collaborative Filtering
# --------------------------------------------------

# User-based filtering finds users with similar
# rating patterns.
#
# It recommends movies liked by similar users.

# Calculate similarity between users.
# Each row represents a user's movie ratings.

user_similarity = cosine_similarity(df)

user_similarity_df = pd.DataFrame(
    user_similarity,
    index=df.index,
    columns=df.index
)

print("\nUser Similarity Matrix:")
print(user_similarity_df.round(2))


# --------------------------------------------------
# 3. Recommend movies using similar users
# --------------------------------------------------

def recommend_using_users(user_name, number=3):
    """
    Recommend movies based on similar users.

    Only users who have rated a movie contribute
    to that movie's recommendation score.
    """

    if user_name not in df.index:
        print("User not found.")
        return

    # Similarity scores for the selected user.
    similarities = user_similarity_df.loc[user_name]

    # Exclude the selected user.
    similarities = similarities.drop(user_name)

    # Identify movies that the selected user
    # has not rated.
    unrated_movies = df.loc[user_name] == 0

    recommendations = {}

    for movie in df.columns:

        if unrated_movies[movie]:

            # Only consider users who rated this movie.
            rated_users = df.index[df[movie] > 0]

            # Calculate similarity-weighted ratings.
            numerator = 0
            denominator = 0

            for other_user in rated_users:

                similarity = similarities[other_user]

                if similarity > 0:

                    numerator += (
                        similarity * df.loc[other_user, movie]
                    )

                    denominator += similarity

            if denominator > 0:

                predicted_rating = numerator / denominator

                recommendations[movie] = predicted_rating

    # Sort recommendations by predicted rating.
    sorted_recommendations = sorted(
        recommendations.items(),
        key=lambda x: x[1],
        reverse=True
    )

    print(f"\nUser-Based Recommendations for {user_name}:")

    if not sorted_recommendations:
        print("No recommendations available.")
        return

    for movie, score in sorted_recommendations[:number]:

        print(f"{movie}: Predicted Rating = {score:.2f}")


# --------------------------------------------------
# 4. Item-Based Collaborative Filtering
# --------------------------------------------------

# Item-based filtering calculates similarity
# between movies based on users' rating patterns.

# Transpose the matrix:
# Rows now represent movies.
# Columns now represent users.

item_similarity = cosine_similarity(df.T)

item_similarity_df = pd.DataFrame(
    item_similarity,
    index=df.columns,
    columns=df.columns
)

print("\nItem Similarity Matrix:")
print(item_similarity_df.round(2))


# --------------------------------------------------
# 5. Recommend movies using similar items
# --------------------------------------------------

def recommend_using_items(user_name, number=3):
    """
    Recommend movies based on similarity to movies
    the user has already rated.

    The user's ratings are used to weight the
    similarity scores.
    """

    if user_name not in df.index:
        print("User not found.")
        return

    user_ratings = df.loc[user_name]

    # Find movies already rated by the user.
    rated_movies = user_ratings[user_ratings > 0]

    # Find movies not yet rated by the user.
    unrated_movies = user_ratings[user_ratings == 0]

    recommendations = {}

    for movie in unrated_movies.index:

        numerator = 0
        denominator = 0

        # Compare the candidate movie with
        # every movie already rated by the user.

        for rated_movie, rating in rated_movies.items():

            similarity = item_similarity_df.loc[
                movie, rated_movie
            ]

            # Use positive similarities for this
            # simple weighted recommendation example.
            if similarity > 0:

                numerator += similarity * rating

                denominator += similarity

        if denominator > 0:

            predicted_rating = numerator / denominator

            recommendations[movie] = predicted_rating

    # Sort by predicted rating.
    sorted_recommendations = sorted(
        recommendations.items(),
        key=lambda x: x[1],
        reverse=True
    )

    print(f"\nItem-Based Recommendations for {user_name}:")

    if not sorted_recommendations:
        print("No recommendations available.")
        return

    for movie, score in sorted_recommendations[:number]:

        print(f"{movie}: Predicted Rating = {score:.2f}")


# --------------------------------------------------
# 6. Generate recommendations
# --------------------------------------------------

recommend_using_users("User_1", number=3)

recommend_using_items("User_1", number=3)


# --------------------------------------------------
# 7. Compare both approaches
# --------------------------------------------------

print("\nCollaborative Filtering Approaches:")

print("User-Based:")
print("Finds users with similar preferences.")

print("\nItem-Based:")
print("Finds items that receive similar rating patterns.")