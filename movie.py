import streamlit as st
import pandas as pd
import re
import html
import pickle
import nltk
from nltk.corpus import stopwords

nltk.download("stopwords")

# ---------- Page Config ----------
st.set_page_config(
    page_title="Movie Review Sentiment", page_icon="🎬", layout="centered"
)


@st.cache_data
def load_data():
    try:
        return pd.read_csv("movie_sentiment_recommendation_dataset.csv")
    except FileNotFoundError:
        return pd.DataFrame(columns=["review", "sentiment"])


df = load_data()

# ---------- Custom CSS (React-style) ----------
st.markdown(
    """
<style>
body {
    background-color: #0f172a;
}
.card, [data-testid="stForm"] {
    background: #1e293b;
    padding: 25px;
    border-radius: 16px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.3);
}
[role="status"] h3 {
    color: #38bdf8;
}
[role="status"] p {
    color: #cbd5e1;
}
.title {
    text-align: center;
    font-size: 36px;
    font-weight: 700;
    color: #38bdf8;
}
.subtitle {
    text-align: center;
    color: #cbd5f5;
}
.result-positive {
    background: #14532d;
    padding: 15px;
    border-radius: 12px;
    color: #86efac;
    text-align: center;
    font-size: 22px;
}
.result-negative {
    background: #7f1d1d;
    padding: 15px;
    border-radius: 12px;
    color: #fecaca;
    text-align: center;
    font-size: 22px;
}
.result-neutral {
    background: #475569;
    padding: 15px;
    border-radius: 12px;
    color: #e2e8f0;
    text-align: center;
    font-size: 22px;
}
.stat-box {
    background: #334155;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    margin: 10px 0;
}
.stat-value {
    font-size: 32px;
    font-weight: 700;
}
.stat-label {
    font-size: 16px;
    color: #cbd5e1;
}
</style>
""",
    unsafe_allow_html=True,
)

# ---------- Text Cleaning ----------
stop_words = stopwords.words("english")


def clean_text(text):
    text = re.sub(r"[^a-zA-Z]", " ", text)
    text = text.lower()
    text = text.split()
    text = [word for word in text if word not in stop_words]
    return " ".join(text)


# ---------- Load Model and Vectorizer ----------
try:
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
    with open("vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)
except FileNotFoundError:
    st.error("Model files not found. Please run the Jupyter notebook first.")
    st.stop()

# ---------- UI ----------
with st.form(key="search_form", border=False, clear_on_submit=False):
    st.markdown(
        "<div class='title'>🎬 Movie Review Sentiment Analysis</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<div class='subtitle'>NLP-based Polarity Detection</div><br>",
        unsafe_allow_html=True,
    )
    movie_name = st.text_input(
        "✍️ Enter a Movie Name", placeholder="e.g., Inception, Shutter Island"
    )
    submit_button = st.form_submit_button("🔍 Analyze Sentiment")
    if submit_button:
        if movie_name.strip() == "":
            st.warning("Please enter a movie name")
        else:
            safe_movie_name = html.escape(movie_name)
            with st.spinner(f"Searching for reviews mentioning '{safe_movie_name}'..."):
                relevant_reviews = df[
                    df["review"].str.contains(
                        movie_name, case=False, na=False, regex=False
                    )
                ]
                if len(relevant_reviews) == 0:
                    st.markdown(
                        f"<div role='status' style='background: #7f1d1d; padding: 15px; border-radius: 12px; color: #fecaca; text-align: center;'>No reviews found in the dataset for '<strong>{safe_movie_name}</strong>'. Please try another movie.</div>",
                        unsafe_allow_html=True,
                    )
                else:
                    reviews_text = relevant_reviews["review"].tolist()
                    clean_reviews = [clean_text(r) for r in reviews_text]
                    vectors = vectorizer.transform(clean_reviews)
                    probs = model.predict_proba(vectors)
                    pos_count, neg_count, neu_count = 0, 0, 0
                    pos_idx, neg_idx = list(model.classes_).index("positive"), list(
                        model.classes_
                    ).index("negative")
                    for prob in probs:
                        if prob[pos_idx] > 0.6:
                            pos_count += 1
                        elif prob[neg_idx] > 0.6:
                            neg_count += 1
                        else:
                            neu_count += 1
                    total = len(reviews_text)
                    st.markdown(
                        f"<div role='status'><h3 style='margin-bottom: 0;'>Results for '<strong>{safe_movie_name}</strong>'</h3><p>Found exactly {total} review(s) mentioning this movie.</p></div>",
                        unsafe_allow_html=True,
                    )
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.markdown(
                            f"<div class='stat-box'><div class='stat-label'>Positive</div><div class='stat-value' style='color: #86efac;'>{pos_count}</div></div>",
                            unsafe_allow_html=True,
                        )
                    with col2:
                        st.markdown(
                            f"<div class='stat-box'><div class='stat-label'>Neutral</div><div class='stat-value' style='color: #e2e8f0;'>{neu_count}</div></div>",
                            unsafe_allow_html=True,
                        )
                    with col3:
                        st.markdown(
                            f"<div class='stat-box'><div class='stat-label'>Negative</div><div class='stat-value' style='color: #fca5a5;'>{neg_count}</div></div>",
                            unsafe_allow_html=True,
                        )
                    st.markdown("<br>", unsafe_allow_html=True)
                    if pos_count > neg_count and pos_count >= neu_count:
                        st.markdown(
                            "<div class='result-positive'>😊 Overall Positive</div>",
                            unsafe_allow_html=True,
                        )
                    elif neg_count > pos_count and neg_count >= neu_count:
                        st.markdown(
                            "<div class='result-negative'>☹️ Overall Negative</div>",
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(
                            "<div class='result-neutral'>😐 Overall Neutral</div>",
                            unsafe_allow_html=True,
                        )
