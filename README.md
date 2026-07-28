# 🎬 Movie Recommendation System

**DevRise Internship Program — Batch 1 (2026) — AI & ML — Task 3: Final Project**
**Track:** 4-Week Interns

A content-based movie recommendation engine built with **TF-IDF** and
**cosine similarity**. Given a movie you liked, it recommends similar
titles based on genres, director, cast, and plot overview — no user
ratings required.

## Overview

- **Approach:** Content-based filtering (TF-IDF over genres + director +
  cast + overview, ranked by cosine similarity).
- **Catalog:** 50 curated movies spanning action, sci-fi, drama,
  animation, and more (`data/movies.csv`).
- **Interfaces:** an interactive console shell (`cli.py`) and an
  optional Streamlit web GUI (`app.py`) — both call the same engine in
  `src/recommender.py`.
- **Evaluation:** `evaluate.py` simulates a recommendation request for
  every movie in the catalog and reports latency, relevance, and
  coverage — see `PERFORMANCE_REPORT.md`.
- **Notebook:** `Movie_Recommendation_System.ipynb` walks through the
  full pipeline with explanations and a genre-distribution chart.

See `ARCHITECTURE.md` for the full data flow and design rationale.

## Project structure

```
movie-recommender/
├── data/
│   ├── generate_dataset.py       # builds movies.csv
│   └── movies.csv                # the movie catalog
├── src/
│   └── recommender.py            # core TF-IDF + cosine similarity engine
├── screenshots/
│   ├── cli_demo.png              # rendered CLI session
│   └── genre_distribution.png    # from the notebook
├── cli.py                        # interactive console shell (required)
├── app.py                        # optional Streamlit web GUI
├── evaluate.py                   # performance evaluation harness
├── Movie_Recommendation_System.ipynb
├── PERFORMANCE_REPORT.md         # output of evaluate.py
├── ARCHITECTURE.md               # data flow & design notes
├── requirements.txt
└── README.md
```

## Setup

Requires Python 3.9+.

```bash
# 1. Clone the repo
git clone <your-repo-url>
cd movie-recommender

# 2. (Recommended) create a virtual environment
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

The catalog (`data/movies.csv`) is already generated and committed. To
rebuild it from scratch:

```bash
python data/generate_dataset.py
```

## Usage

### Console shell

```bash
python cli.py
```

```
movie-recommender> Inception
  Inception (2010) - Action|Sci-Fi|Thriller
  Directed by Christopher Nolan
  Because you liked this, you might also enjoy:

   1. Django Unchained                              similarity: 0.0856
   2. Interstellar                                  similarity: 0.0819
   3. The Prestige                                  similarity: 0.08
   4. Memento                                       similarity: 0.0767
   5. The Dark Knight                               similarity: 0.067
```

Other commands inside the shell: `list` (all titles), `info <title>`
(movie details), `help`, `exit`.

### Web GUI (optional)

```bash
streamlit run app.py
```

Opens a browser UI to pick a movie from a dropdown and view its Top-N
recommendations.

### Notebook

```bash
jupyter notebook Movie_Recommendation_System.ipynb
```

### Evaluation

```bash
python evaluate.py
```

Regenerates `PERFORMANCE_REPORT.md` with fresh timing and relevance
numbers for the current catalog and model.

## How it works, briefly

1. Each movie's genres, director, cast, and overview are combined into
   one text field.
2. `TfidfVectorizer` turns that field into a weighted word vector per
   movie, down-weighting common words automatically.
3. `cosine_similarity` computes how close every pair of movies is in
   that vector space.
4. Recommending a title is a lookup into the pre-computed similarity
   matrix, sorted and truncated to the Top-N — see `ARCHITECTURE.md`
   for the full diagram.

## Deliverables checklist (Task 3)

- [x] Python script files / Jupyter Notebook outlining the recommendation logic
- [x] Screenshots of the recommendation output (`screenshots/`)
- [ ] Demo video (2–5 min) — record locally after reviewing the app; not something this repo can generate for you
- [ ] GitHub repository link — push this project and keep it public until evaluation is complete
- [x] Well-documented README.md (this file)
- [x] Clean, organized project structure
- [x] Performance evaluation report (`PERFORMANCE_REPORT.md`)
- [x] Project architecture doc (`ARCHITECTURE.md`)
