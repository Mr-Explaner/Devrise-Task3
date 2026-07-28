"""
cli.py
------
Interactive console shell for the movie recommendation engine.

Usage:
    python cli.py

Commands inside the shell:
    <movie title>   Show the top 5 recommendations for that movie
    list            List every movie title in the catalog
    info <title>    Show details (genres, director, cast, overview)
    help            Show this command list
    exit / quit     Leave the shell
"""

import sys
from src.recommender import MovieRecommender

BANNER = r"""
============================================================
  Movie Recommendation System
  DevRise Internship Program - Batch 1 (2026) - AI & ML
  Content-based filtering (TF-IDF + Cosine Similarity)
============================================================
Type a movie title to get recommendations, or 'help' for commands.
"""


def print_recommendations(engine: MovieRecommender, title: str):
    exact = title.lower() in engine._title_to_index
    resolved_title = title
    if not exact:
        closest = engine.find_closest_title(title)
        if closest is None:
            print(f"  No close match found for '{title}'. Try 'list' to see all titles.")
            return
        print(f"  Did you mean '{closest}'? Showing results for it.")
        resolved_title = closest

    info = engine.movie_info(resolved_title)
    print(f"\n  {info['title']} ({info['year']}) - {info['genres']}")
    print(f"  Directed by {info['director']}")
    print("  Because you liked this, you might also enjoy:\n")

    for rank, (rec_title, score) in enumerate(engine.recommend(resolved_title, top_n=5), start=1):
        print(f"   {rank}. {rec_title:<45} similarity: {score}")
    print()


def main():
    print(BANNER)
    engine = MovieRecommender()

    while True:
        try:
            user_input = input("movie-recommender> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            sys.exit(0)

        if not user_input:
            continue

        command = user_input.lower()

        if command in ("exit", "quit"):
            print("Goodbye!")
            break

        elif command == "help":
            print(__doc__)

        elif command == "list":
            titles = engine.all_titles()
            for i, t in enumerate(titles, start=1):
                print(f"  {i:>2}. {t}")

        elif command.startswith("info "):
            title = user_input[5:].strip()
            info = engine.movie_info(title) or engine.movie_info(engine.find_closest_title(title) or "")
            if info:
                print(f"\n  {info['title']} ({info['year']})")
                print(f"  Genres:   {info['genres']}")
                print(f"  Director: {info['director']}")
                print(f"  Cast:     {info['cast']}")
                print(f"  Overview: {info['overview']}\n")
            else:
                print(f"  No movie found matching '{title}'.")

        else:
            print_recommendations(engine, user_input)


if __name__ == "__main__":
    main()
