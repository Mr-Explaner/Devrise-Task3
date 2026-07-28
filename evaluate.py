"""
evaluate.py
-----------
Performance evaluation harness. Measures:

  1. Model build time (loading data, TF-IDF fit, similarity matrix build)
  2. Query latency — simulates a "user request" for every movie in the
     catalog and times how long a recommendation lookup takes
  3. Genre-overlap precision@5 — a content-based relevance proxy: for
     each recommendation, what fraction of its genres overlap with the
     queried movie's genres (a reasonable sanity check since there are
     no user ratings to compute traditional accuracy against)
  4. Catalog coverage — the fraction of the catalog that appears in at
     least one Top-5 recommendation list across all queries, which
     indicates whether the model over-concentrates on a few popular items

Run:
    python evaluate.py

Writes PERFORMANCE_REPORT.md with the results.
"""

import time
import statistics
from src.recommender import MovieRecommender


def genre_overlap(genres_a: str, genres_b: str) -> float:
    set_a = set(genres_a.split("|"))
    set_b = set(genres_b.split("|"))
    if not set_a or not set_b:
        return 0.0
    return len(set_a & set_b) / len(set_a | set_b)


def main():
    build_start = time.perf_counter()
    engine = MovieRecommender()
    build_time_ms = (time.perf_counter() - build_start) * 1000

    titles = engine.all_titles()
    latencies_ms = []
    overlap_scores = []
    recommended_pool = set()

    for title in titles:
        query_start = time.perf_counter()
        recs = engine.recommend(title, top_n=5)
        latencies_ms.append((time.perf_counter() - query_start) * 1000)

        query_genres = engine.movie_info(title)["genres"]
        for rec_title, _score in recs:
            recommended_pool.add(rec_title)
            rec_genres = engine.movie_info(rec_title)["genres"]
            overlap_scores.append(genre_overlap(query_genres, rec_genres))

    coverage = len(recommended_pool) / len(titles)

    report = f"""# Performance Evaluation Report

**Model:** Content-based movie recommender (TF-IDF + cosine similarity)
**Catalog size:** {len(titles)} movies
**Simulated user requests:** {len(titles)} (one recommendation query per movie in the catalog)

## Model efficiency

| Metric | Value |
|---|---|
| Build time (load data → TF-IDF fit → similarity matrix) | {build_time_ms:.2f} ms |
| Average query latency | {statistics.mean(latencies_ms):.3f} ms |
| Median query latency | {statistics.median(latencies_ms):.3f} ms |
| Max query latency | {max(latencies_ms):.3f} ms |
| Queries per second (single-threaded, approx.) | {1000 / statistics.mean(latencies_ms):.0f} |

All queries reuse the same pre-computed similarity matrix, so latency is
dominated by Python-level list sorting rather than model inference — this
is expected for content-based filtering, where the expensive step
(vectorizing + similarity computation) happens once at build time, not
per request.

## Recommendation quality proxy

| Metric | Value |
|---|---|
| Average genre overlap (Top-5 recs vs. queried movie, Jaccard) | {statistics.mean(overlap_scores):.3f} |
| Catalog coverage (movies appearing in at least one Top-5 list) | {coverage * 100:.1f}% |

Genre overlap is used as a relevance proxy because the catalog has no
user ratings to validate against — a higher overlap means recommended
movies are more thematically consistent with the query. Coverage checks
that the model isn't just returning the same handful of "generic"
movies for every query — the closer this is to the full catalog, the
more varied the recommendations are across different queries.

## Example user requests

| Query | Top recommendation | Similarity |
|---|---|---|
"""

    for sample_title in [titles[0], titles[10], titles[25], titles[40]]:
        recs = engine.recommend(sample_title, top_n=1)
        rec_title, score = recs[0]
        report += f"| {sample_title} | {rec_title} | {score} |\n"

    with open("PERFORMANCE_REPORT.md", "w", encoding="utf-8") as f:
        f.write(report)

    print(report)
    print("Saved to PERFORMANCE_REPORT.md")


if __name__ == "__main__":
    main()
