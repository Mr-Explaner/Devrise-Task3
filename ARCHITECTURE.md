# Project Architecture

## Overview

This is a **content-based** movie recommender: recommendations are
derived entirely from a movie's own attributes (genres, director, cast,
overview), not from other users' ratings. That makes it a good fit for a
small catalog with no interaction history — the common situation for a
new or niche app.

## Data flow

```
data/movies.csv
      |
      v
+-----------------------+
|  MovieRecommender._build()   (src/recommender.py)
|-----------------------|
|  1. Load CSV -> pandas DataFrame
|  2. Combine genres + director + cast + overview
|     into one "tags" string per movie
|  3. TfidfVectorizer.fit_transform(tags)
|        -> tfidf_matrix   (movies x vocabulary terms)
|  4. cosine_similarity(tfidf_matrix)
|        -> similarity_matrix   (movies x movies)
+-----------------------+
      |
      v
  In-memory engine, ready for queries
      |
      +----------------------> cli.py    (console shell loop)
      |
      +----------------------> app.py    (Streamlit web GUI)
      |
      +----------------------> evaluate.py (batch evaluation, offline)
```

## Components

| File | Responsibility |
|---|---|
| `data/generate_dataset.py` | Builds the curated movie catalog into `data/movies.csv`. Swappable for a larger real-world source (MovieLens, TMDB) without touching the model code. |
| `src/recommender.py` | The model itself: loads data, builds TF-IDF vectors, computes the similarity matrix, and exposes `recommend()`, `movie_info()`, and fuzzy title lookup. Both front ends call this one module, so recommendation logic is never duplicated. |
| `cli.py` | Interactive console shell loop front end (required deliverable). |
| `app.py` | Optional Streamlit graphical web GUI front end, using the same engine. |
| `evaluate.py` | Offline batch evaluation: simulates a recommendation request for every movie in the catalog and measures latency, genre-overlap relevance, and catalog coverage. Writes `PERFORMANCE_REPORT.md`. |
| `Movie_Recommendation_System.ipynb` | Notebook walkthrough of the same pipeline, with explanations, a genre-distribution chart, and inline evaluation — for review and documentation. |

## Why TF-IDF + cosine similarity

- **TF-IDF** turns each movie's text profile into a vector where rare,
  distinctive words (a specific director, an unusual genre combination)
  are weighted more heavily than common ones (English stop words are
  removed entirely).
- **Cosine similarity** compares the *direction* of two vectors rather
  than their length, so a movie with a short overview isn't penalized
  against one with a long overview — only the relative word weighting
  matters.
- Both scale well on a catalog this size: the full N×N similarity matrix
  is computed once at startup, so every recommendation query afterward
  is just a matrix row lookup and a sort (see `PERFORMANCE_REPORT.md`
  for measured latency).

## Extending this design

- **More data:** point `data/generate_dataset.py` (or a new loader) at
  MovieLens/TMDB; nothing in `src/recommender.py` assumes a 50-row
  catalog.
- **Collaborative filtering:** once real user ratings exist, a
  ratings-based similarity (or a hybrid of content + collaborative
  scores) could be blended in without changing the front ends.
- **Persistence:** for a larger catalog, `tfidf_matrix` and
  `similarity_matrix` could be pickled/cached instead of rebuilt on
  every process start.
