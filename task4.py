import sys
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies_data = {
    "movie_id": list(range(1, 21)),
    "title": [
        "The Dark Knight", "Inception", "Interstellar", "The Matrix",
        "Avengers: Endgame", "Iron Man", "The Avengers", "Doctor Strange",
        "Forrest Gump", "The Shawshank Redemption", "Schindler's List",
        "Titanic", "The Notebook", "Pride and Prejudice", "La La Land",
        "Toy Story", "Finding Nemo", "The Lion King", "Zootopia",
        "Spirited Away"
    ],
    "genres": [
        "Action Crime Drama", "Action Sci-Fi Thriller", "Sci-Fi Drama Adventure",
        "Action Sci-Fi", "Action Sci-Fi Adventure", "Action Sci-Fi", "Action Sci-Fi",
        "Action Fantasy", "Drama Romance Comedy", "Drama Crime",
        "Drama History War", "Drama Romance", "Drama Romance",
        "Drama Romance Comedy", "Drama Romance Music",
        "Animation Comedy Adventure", "Animation Comedy Adventure",
        "Animation Drama Adventure", "Animation Comedy Adventure",
        "Animation Fantasy Adventure"
    ],
    "director": [
        "Christopher Nolan", "Christopher Nolan", "Christopher Nolan", "Wachowski Sisters",
        "Russo Brothers", "Jon Favreau", "Joss Whedon", "Scott Derrickson",
        "Robert Zemeckis", "Frank Darabont", "Steven Spielberg",
        "James Cameron", "Nick Cassavetes", "Joe Wright", "Damien Chazelle",
        "John Lasseter", "Andrew Stanton", "Roger Allers", "Byron Howard",
        "Hayao Miyazaki"
    ],
    "rating": [9.0, 8.8, 8.6, 8.7, 8.4, 7.9, 8.0, 7.5,
               8.8, 9.3, 8.9, 7.8, 7.8, 7.8, 8.0,
               8.3, 8.1, 8.5, 8.0, 8.6],
    "year": [2008, 2010, 2014, 1999, 2019, 2008, 2012, 2016,
             1994, 1994, 1993, 1997, 2004, 2005, 2016,
             1995, 2003, 1994, 2016, 2001]
}

ratings_data = {
    "user_id": [1,1,1,1,1, 2,2,2,2, 3,3,3,3, 4,4,4,4, 5,5,5],
    "movie_id": [1,2,3,5,6, 1,2,4,7, 9,10,11,12, 14,15,12,9, 16,17,18],
    "rating":   [5,5,4,4,4, 5,4,5,5, 5,5,5,4,   4,5,5,4,   5,5,5]
}

movies_df = pd.DataFrame(movies_data)
ratings_df = pd.DataFrame(ratings_data)

def build_content_model(df):
    df = df.copy()
    df["features"] = df["genres"] + " " + df["director"]
    tfidf = TfidfVectorizer(stop_words="english")
    tfidf_matrix = tfidf.fit_transform(df["features"])
    similarity = cosine_similarity(tfidf_matrix)
    return similarity

def content_based_recommend(movie_title, n=5):
    similarity = build_content_model(movies_df)
    movie_title_lower = movie_title.lower()
    titles_lower = movies_df["title"].str.lower().tolist()

    if movie_title_lower not in titles_lower:
        matches = [t for t in titles_lower if movie_title_lower in t]
        if not matches:
            return pd.DataFrame()
        movie_title_lower = matches[0]

    idx = titles_lower.index(movie_title_lower)
    sim_scores = list(enumerate(similarity[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = [s for s in sim_scores if s[0] != idx][:n]

    movie_indices = [s[0] for s in sim_scores]
    scores = [round(s[1], 3) for s in sim_scores]

    result = movies_df.iloc[movie_indices][["title", "genres", "rating", "year"]].copy()
    result["similarity_score"] = scores
    return result.reset_index(drop=True)

def collaborative_recommend(user_id, n=5):
    user_movie = ratings_df.pivot_table(index="user_id", columns="movie_id", values="rating").fillna(0)

    if user_id not in user_movie.index:
        return pd.DataFrame()

    user_sim = cosine_similarity(user_movie)
    user_sim_df = pd.DataFrame(user_sim, index=user_movie.index, columns=user_movie.index)

    similar_users = user_sim_df[user_id].drop(user_id).sort_values(ascending=False)
    top_users = similar_users.head(3).index.tolist()

    seen_movies = set(ratings_df[ratings_df["user_id"] == user_id]["movie_id"])

    candidates = ratings_df[
        (ratings_df["user_id"].isin(top_users)) &
        (~ratings_df["movie_id"].isin(seen_movies))
    ]

    if candidates.empty:
        return pd.DataFrame()

    scored = candidates.groupby("movie_id")["rating"].mean().sort_values(ascending=False)
    top_movie_ids = scored.head(n).index.tolist()

    result = movies_df[movies_df["movie_id"].isin(top_movie_ids)][
        ["title", "genres", "rating", "year"]
    ].copy()

    result = result.sort_values("rating", ascending=False).reset_index(drop=True)
    return result

def top_rated_by_genre(genre, n=5):
    filtered = movies_df[movies_df["genres"].str.contains(genre, case=False)]
    return filtered.sort_values("rating", ascending=False).head(n)[
        ["title", "genres", "rating", "year"]
    ].reset_index(drop=True)

def show_all_movies():
    for _, row in movies_df.iterrows():
        print(row["movie_id"], row["title"], row["year"], row["rating"])

def main():
    while True:
        print("\n1. Content-Based")
        print("2. Collaborative")
        print("3. Top Genre")
        print("4. Show Movies")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "5":
            break

        elif choice == "4":
            show_all_movies()

        elif choice == "1":
            show_all_movies()
            movie = input("Enter movie name: ")
            results = content_based_recommend(movie)
            print(results)

        elif choice == "2":
            uid = int(input("Enter user id: "))
            results = collaborative_recommend(uid)
            print(results)

        elif choice == "3":
            genre = input("Enter genre: ")
            results = top_rated_by_genre(genre)
            print(results)

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()