"""
recommender.py
---------------
Core content-based recommendation engine.

Pipeline:
    1. Load the movie catalog (data/movies.csv).
    2. Build a single "tags" string per movie by combining genres,
       director, cast, and overview.
    3. Vectorize tags with TF-IDF (Term Frequency - Inverse Document
       Frequency), which turns each movie into a weighted word vector
       and down-weights common words that don't discriminate between
       movies.
    4. Compute pairwise cosine similarity between every pair of movies.
       Cosine similarity measures the angle between two vectors, so it
       naturally handles movies with different amounts of text.
    5. To recommend, look up a movie's row in the similarity matrix and
       return the highest-scoring other movies.

This is "content-based" filtering: recommendations come purely from a
movie's own attributes, not from other users' ratings, so it works well
on a small catalog with no interaction history.
"""

import os
import difflib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "movies.csv")


class MovieRecommender:
    def __init__(self, data_path: str = DATA_PATH):
        self.data_path = data_path
        self.df = None
        self.tfidf_matrix = None
        self.similarity_matrix = None
        self._title_to_index = {}
        self._build()

    # ------------------------------------------------------------------
    # Pipeline steps
    # ------------------------------------------------------------------

    def _build(self):
        self.df = pd.read_csv(self.data_path)
        self.df["tags"] = (
            self.df["genres"].fillna("").str.replace("|", " ", regex=False) + " "
            + self.df["director"].fillna("") + " "
            + self.df["cast"].fillna("").str.replace(",", " ", regex=False) + " "
            + self.df["overview"].fillna("")
        ).str.lower()

        vectorizer = TfidfVectorizer(stop_words="english")
        self.tfidf_matrix = vectorizer.fit_transform(self.df["tags"])
        self.similarity_matrix = cosine_similarity(self.tfidf_matrix)

        self._title_to_index = {
            title.lower(): idx for idx, title in enumerate(self.df["title"])
        }

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def all_titles(self):
        return list(self.df["title"])

    def find_closest_title(self, query: str, cutoff: float = 0.5):
        """Fuzzy-match a user query against known titles. Returns the
        best match, or None if nothing is close enough."""
        matches = difflib.get_close_matches(
            query.lower(), self._title_to_index.keys(), n=1, cutoff=cutoff
        )
        return self.df["title"].iloc[self._title_to_index[matches[0]]] if matches else None

    def recommend(self, title: str, top_n: int = 5):
        """Return up to top_n (title, similarity_score) tuples most
        similar to the given movie title. Raises KeyError if the title
        is not an exact match — use find_closest_title first for fuzzy
        lookups from user input."""
        key = title.lower()
        if key not in self._title_to_index:
            raise KeyError(f"'{title}' not found in catalog")

        idx = self._title_to_index[key]
        scores = list(enumerate(self.similarity_matrix[idx]))
        scores.sort(key=lambda pair: pair[1], reverse=True)

        recommendations = []
        for other_idx, score in scores:
            if other_idx == idx:
                continue
            recommendations.append((self.df["title"].iloc[other_idx], round(float(score), 4)))
            if len(recommendations) == top_n:
                break

        return recommendations

    def movie_info(self, title: str):
        key = title.lower()
        if key not in self._title_to_index:
            return None
        row = self.df.iloc[self._title_to_index[key]]
        return {
            "title": row["title"],
            "year": int(row["year"]),
            "genres": row["genres"],
            "director": row["director"],
            "cast": row["cast"],
            "overview": row["overview"],
        }


if __name__ == "__main__":
    engine = MovieRecommender()
    demo_title = "Inception"
    print(f"Because you watched '{demo_title}':")
    for rec_title, score in engine.recommend(demo_title, top_n=5):
        print(f"  {rec_title}  (similarity: {score})")
