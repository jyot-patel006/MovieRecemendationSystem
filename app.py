import pandas as pd
import streamlit as st
import pickle

# Inject custom CSS for a premium dark theme, hover effects, and gradient movie cards
st.markdown("""
<style>
    /* Global Page Styling */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
        color: #f8fafc;
        font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    }
    
    /* Header/Title */
    .main-title {
        font-weight: 800;
        background: linear-gradient(to right, #6366f1, #a855f7, #ec4899);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-top: 1rem;
        margin-bottom: 2rem;
        font-size: 2.8rem;
    }
    
    /* Subtitle and Selectbox labels */
    div[data-testid="stMarkdownContainer"] p {
        color: #cbd5e1;
    }
    
    /* Premium Movie Card Container */
    .movie-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 14px;
        padding: 10px;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.2);
        margin-bottom: 15px;
        cursor: pointer;
    }
    
    .movie-card:hover {
        transform: translateY(-8px);
        border-color: rgba(99, 102, 241, 0.5);
        box-shadow: 0 12px 30px rgba(99, 102, 241, 0.3);
        background: rgba(255, 255, 255, 0.06);
    }
    
    /* Dynamic Poster Cover */
    .movie-poster-fallback {
        width: 100%;
        aspect-ratio: 2/3;
        border-radius: 10px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        padding: 15px;
        text-align: center;
        box-shadow: inset 0 0 40px rgba(0, 0, 0, 0.5);
        color: #ffffff;
        font-weight: 700;
        font-size: 1.1rem;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-sizing: border-box;
    }
    
    .movie-icon {
        font-size: 2.2rem;
        margin-bottom: 12px;
        filter: drop-shadow(0 2px 4px rgba(0,0,0,0.3));
    }
</style>
""", unsafe_allow_html=True)

# Load data
with open('movie_data.pkl', 'rb') as file:
    movies, cosine_sim = pickle.load(file)

def get_recommendations(title, cosine_sim=cosine_sim):
    idx = movies[movies['title'] == title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:11]  # Get top 10 similar movies
    movie_indices = [i[0] for i in sim_scores]
    return movies[['title', 'movie_id']].iloc[movie_indices]

def get_gradient_css(title):
    # Algorithmically select a rich gradient based on the movie title length and characters
    gradients = [
        "linear-gradient(135deg, #1e3a8a, #3b82f6)",  # Vibrant Blue
        "linear-gradient(135deg, #311042, #701a75)",  # Deep Purple
        "linear-gradient(135deg, #064e3b, #10b981)",  # Emerald Green
        "linear-gradient(135deg, #7c2d12, #f97316)",  # Sunset Orange
        "linear-gradient(135deg, #4c1d95, #8b5cf6)",  # Indigo Purple
        "linear-gradient(135deg, #881337, #f43f5e)",  # Crimson Red
        "linear-gradient(135deg, #1e293b, #475569)",  # Modern Slate
        "linear-gradient(135deg, #78350f, #d97706)",  # Amber Gold
        "linear-gradient(135deg, #111827, #374151)",  # Charcoal Gray
        "linear-gradient(135deg, #0369a1, #0ea5e9)",  # Sky Blue
    ]
    idx = sum(ord(c) for c in title) % len(gradients)
    return gradients[idx]

# Render Title
st.markdown('<div class="main-title">🎬 Movie Recommendation System</div>', unsafe_allow_html=True)

# Select box
selected_movie = st.selectbox("Search or select a movie:", movies['title'].values)

if st.button("Recommend"):
    recommendations = get_recommendations(selected_movie)
    st.write("### Top 10 recommended movies for you:")

    # Create a 2x5 grid layout
    for i in range(0, 10, 5):  # Loop over rows (2 rows, 5 movies each)
        cols = st.columns(5)  # Create 5 columns for each row

        for col, j in zip(cols, range(i, i + 5)):
            if j < len(recommendations):
                movie_title = recommendations.iloc[j]['title']
                gradient = get_gradient_css(movie_title)

                with col:
                    card_html = f"""
                    <div class="movie-card">
                        <div class="movie-poster-fallback" style="background: {gradient};">
                            <div class="movie-icon">🎬</div>
                            <div>{movie_title}</div>
                        </div>
                    </div>
                    """
                    st.markdown(card_html, unsafe_allow_html=True)