# 🎬 Movie Recommendation System

A **content-based movie recommender** built on the **TMDB 5000 Movies** dataset. Pick a movie you like, and the system suggests the **10 most similar movies** based on genre, keywords, cast and director. It comes with an interactive **Streamlit** web app.

---

## ✨ Features

- **Content-based filtering** using TF-IDF and cosine similarity
- Recommends the **top 10 similar movies** for any of about 4,800 titles
- **Streamlit web app** with:
  - a searchable movie dropdown
  - a dark gradient theme
  - movie cards in a 2 × 5 grid with hover animations

---

## 📊 Dataset

[TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) (Kaggle)

| File | Contents |
|------|----------|
| `tmdb_5000_movies.csv` | Title, overview, genres, keywords, budget, revenue, popularity, ratings, and more |
| `tmdb_5000_credits.csv` | Cast and crew for each movie |

---

## 🧠 How It Works

### 1. Data preparation (`MovieRecemendationSystem.ipynb`)

1. **Merge** the movies and credits datasets on `title`
2. **Keep the useful columns**: `movie_id`, `title`, `overview`, `genres`, `keywords`, `cast`, `crew`
3. **Parse the JSON-like columns** into plain lists of names:
   - `genres` → e.g. `[Action, Adventure, Fantasy]`
   - `keywords` → e.g. `[space war, future, alien]`
   - `cast` → **top 3 actors** only
   - `crew` → **director** only
4. **Build a `tags` column**: genres + keywords + cast + director, joined into one lowercase string

### 2. Vectorization and similarity

```text
tags ──→ TfidfVectorizer(stop_words="english") ──→ TF-IDF matrix ──→ cosine_similarity ──→ movie × movie similarity matrix
```

### 3. Recommendation

For the selected movie, the system sorts all other movies by cosine similarity and returns the **top 10**.

**Example:** `The Dark Knight Rises` →

```text
The Dark Knight
Interstellar
The Prestige
Batman Begins
Inception
...
```

The processed data and the similarity matrix are saved to `movie_data.pkl`, which the web app loads.

---

## 📂 Project Structure

```text
MovieRecemendationSystem/
├── tmdb_5000_movies.csv              # Movie metadata
├── tmdb_5000_credits.csv             # Cast and crew
├── MovieRecemendationSystem.ipynb    # Data processing and model building
├── app.py                            # Streamlit web app
└── README.md
```

> `movie_data.pkl` is **not included** in the repo (it's in `.gitignore` because the similarity matrix is large). Run the notebook to generate it.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or later

### 1. Clone the repository

```bash
git clone https://github.com/jyot-patel006/MovieRecemendationSystem.git
cd MovieRecemendationSystem
```

### 2. Install dependencies

```bash
pip install pandas numpy scikit-learn streamlit jupyter
```

### 3. Generate `movie_data.pkl`

```bash
jupyter notebook MovieRecemendationSystem.ipynb
```

Run the cells to process the data. The last cell saves `movie_data.pkl`.

### 4. Run the web app

```bash
streamlit run app.py
```

Open the URL Streamlit prints (usually `http://localhost:8501`), pick a movie, and click **Recommend**.

---

## ⚠️ Limitations

- **Content-based only**: recommendations ignore user ratings and viewing history, so everyone gets the same suggestions for the same movie.
- The **overview** text isn't used in the tags. Adding it could improve results.
- The app shows gradient cards with movie titles instead of real posters.

## 🔮 Future Improvements

- Fetch real movie posters from the [TMDB API](https://developer.themoviedb.org/)
- Add the movie overview to the tags and apply stemming
- Add collaborative filtering for personalized recommendations
- Deploy to Streamlit Community Cloud

---

## 🛠️ Tech Stack

Python · pandas · NumPy · scikit-learn (TF-IDF, cosine similarity) · Streamlit · Jupyter Notebook

## 👤 Author

**Jyot Patel**: [@jyot-patel006](https://github.com/jyot-patel006)
