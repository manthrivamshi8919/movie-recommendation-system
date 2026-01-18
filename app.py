import streamlit as st
import pickle
import pandas as pd
import requests
import time
from requests.adapters import HTTPAdapter, Retry

# ==============================
# CONFIGURATION
# ==============================
API_KEY = "9c01bc51e3095c9d889d05989bec36d1"   # <-- replace with your TMDB API key

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

# ==============================
# LOAD DATA
# ==============================
movies = pickle.load(open('movies_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# ==============================
# REQUEST SESSION WITH RETRY
# ==============================
session = requests.Session()
retries = Retry(
    total=5,
    backoff_factor=1,
    status_forcelist=[500, 502, 503, 504]
)
session.mount("https://", HTTPAdapter(max_retries=retries))

# ==============================
# FETCH MOVIE POSTER
# ==============================
def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
        response = session.get(url, timeout=5)
        data = response.json()

        if 'poster_path' in data and data['poster_path']:
            return "https://image.tmdb.org/t/p/w500" + data['poster_path']
        else:
            return None
    except Exception:
        return None

# ==============================
# RECOMMENDATION LOGIC
# ==============================
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    recommended_movies = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    movie_names = []
    movie_posters = []

    for i in recommended_movies:
        movie_id = movies.iloc[i[0]].movie_id
        movie_names.append(movies.iloc[i[0]].title)
        movie_posters.append(fetch_poster(movie_id))

    return movie_names, movie_posters

# ==============================
# STREAMLIT UI
# ==============================
st.title("🎬 Movie Recommendation System")
st.write("Select a movie and get similar movie recommendations.")

selected_movie = st.selectbox(
    "Select a Movie",
    movies['title'].values
)

if st.button("Recommend"):
    with st.spinner("Finding best recommendations..."):
        names, posters = recommend(selected_movie)

    st.subheader("Recommended Movies")

    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            if poster:
                st.image(poster, use_container_width=True)
            else:
                st.text("Poster not available")
            st.caption(name)
