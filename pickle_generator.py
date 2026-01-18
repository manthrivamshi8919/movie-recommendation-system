import pandas as pd
import numpy as np
import ast
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ==============================
# LOAD DATA
# ==============================
movies = pd.read_csv("tmdb_5000_movies.xls")
credits = pd.read_csv("tmdb_5000_credits.xls")

# ==============================
# MERGE DATA
# ==============================
movies = movies.merge(credits, on="title")

# ==============================
# SELECT IMPORTANT COLUMNS
# ==============================
movies = movies[['movie_id', 'title', 'overview', 'genres', 'keywords', 'cast', 'crew']]

# ==============================
# DATA CLEANING FUNCTIONS
# ==============================
def convert(text):
    L = []
    for i in ast.literal_eval(text):
        L.append(i['name'])
    return L

def convert_cast(text):
    L = []
    counter = 0
    for i in ast.literal_eval(text):
        if counter < 3:
            L.append(i['name'])
            counter += 1
        else:
            break
    return L

def fetch_director(text):
    L = []
    for i in ast.literal_eval(text):
        if i['job'] == 'Director':
            L.append(i['name'])
    return L

# ==============================
# APPLY TRANSFORMATIONS
# ==============================
movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)
movies['cast'] = movies['cast'].apply(convert_cast)
movies['crew'] = movies['crew'].apply(fetch_director)

movies.dropna(inplace=True)

# ==============================
# TEXT PROCESSING
# ==============================
movies['overview'] = movies['overview'].apply(lambda x: x.split())

movies['tags'] = (
    movies['overview']
    + movies['genres']
    + movies['keywords']
    + movies['cast']
    + movies['crew']
)

movies['tags'] = movies['tags'].apply(lambda x: " ".join(x))
movies['tags'] = movies['tags'].apply(lambda x: x.lower())

# ==============================
# FINAL DATAFRAME
# ==============================
new_df = movies[['movie_id', 'title', 'tags']]

# ==============================
# VECTORIZE TEXT
# ==============================
cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(new_df['tags']).toarray()

# ==============================
# COSINE SIMILARITY
# ==============================
similarity = cosine_similarity(vectors)

# ==============================
# SAVE PICKLE FILES
# ==============================
pickle.dump(new_df, open('movies_list.pkl', 'wb'))
pickle.dump(similarity, open('similarity.pkl', 'wb'))

print("✅ Pickle files created successfully!")
