# Performance Evaluation Report

**Model:** Content-based movie recommender (TF-IDF + cosine similarity)
**Catalog size:** 50 movies
**Simulated user requests:** 50 (one recommendation query per movie in the catalog)

## Model efficiency

| Metric | Value |
|---|---|
| Build time (load data → TF-IDF fit → similarity matrix) | 8.40 ms |
| Average query latency | 0.126 ms |
| Median query latency | 0.113 ms |
| Max query latency | 0.208 ms |
| Queries per second (single-threaded, approx.) | 7936 |

All queries reuse the same pre-computed similarity matrix, so latency is
dominated by Python-level list sorting rather than model inference — this
is expected for content-based filtering, where the expensive step
(vectorizing + similarity computation) happens once at build time, not
per request.

## Recommendation quality proxy

| Metric | Value |
|---|---|
| Average genre overlap (Top-5 recs vs. queried movie, Jaccard) | 0.377 |
| Catalog coverage (movies appearing in at least one Top-5 list) | 100.0% |

Genre overlap is used as a relevance proxy because the catalog has no
user ratings to validate against — a higher overlap means recommended
movies are more thematically consistent with the query. Coverage checks
that the model isn't just returning the same handful of "generic"
movies for every query — the closer this is to the full catalog, the
more varied the recommendations are across different queries.

## Example user requests

| Query | Top recommendation | Similarity |
|---|---|---|
| The Matrix | The Matrix Reloaded | 0.5007 |
| The Shawshank Redemption | The Green Mile | 0.1156 |
| Spirited Away | My Neighbor Totoro | 0.1684 |
| Up | Inside Out | 0.1583 |
