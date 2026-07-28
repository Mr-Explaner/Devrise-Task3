"""
app.py
------
Optional graphical web GUI for the recommender, built with Streamlit.

Usage:
    streamlit run app.py

This is an alternative front end to cli.py — both call the same
src/recommender.py engine, so recommendation logic never has to be
duplicated between the console and the web UI.
"""

import streamlit as st
from src.recommender import MovieRecommender

st.set_page_config(page_title="Movie Recommender", page_icon="🎬", layout="centered")


@st.cache_resource
def load_engine():
    return MovieRecommender()


engine = load_engine()

st.title("🎬 Movie Recommendation System")
st.caption("DevRise Internship Program - Batch 1 (2026) - AI & ML - Content-based filtering (TF-IDF + Cosine Similarity)")

selected_title = st.selectbox("Pick a movie you enjoyed:", engine.all_titles())
top_n = st.slider("Number of recommendations", min_value=3, max_value=10, value=5)

if st.button("Get recommendations", type="primary"):
    info = engine.movie_info(selected_title)
    st.subheader(f"{info['title']} ({info['year']})")
    st.write(f"**Genres:** {info['genres']}  \n**Director:** {info['director']}  \n**Cast:** {info['cast']}")
    st.write(info["overview"])

    st.divider()
    st.write("### Because you liked this, you might also enjoy:")

    for rank, (rec_title, score) in enumerate(engine.recommend(selected_title, top_n=top_n), start=1):
        rec_info = engine.movie_info(rec_title)
        col1, col2 = st.columns([4, 1])
        with col1:
            st.write(f"**{rank}. {rec_title}** ({rec_info['year']}) — {rec_info['genres']}")
        with col2:
            st.metric("Similarity", f"{score:.2f}")

with st.expander("How this works"):
    st.write(
        "Each movie's genres, director, cast, and overview are combined into a single "
        "text profile, then converted into a TF-IDF vector. Recommendations are the "
        "movies whose vectors have the highest cosine similarity to the selected movie — "
        "no user ratings required."
    )
