# ------------------------------------------------------------
# ✅ NeuroBeats — FINAL UPDATED APP.PY (Correct Cleaning + Models)
# ------------------------------------------------------------

import os
import sys
import base64
import importlib.util
import streamlit as st
import joblib
import numpy as np
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# ------------------------------------------------------------
# ✅ 1. Fix Python Path
# ------------------------------------------------------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

# ------------------------------------------------------------
# ✅ 2. Load recommender.py Dynamically
# ------------------------------------------------------------
recommender_path = os.path.join(os.path.dirname(__file__), "recommender.py")
spec = importlib.util.spec_from_file_location("recommender", recommender_path)
recommender = importlib.util.module_from_spec(spec)
spec.loader.exec_module(recommender)
get_music_recommendation = recommender.get_music_recommendation

# ------------------------------------------------------------
# ✅ 3. Text Cleaning Setup (EXACT MATCH with model_training.ipynb)
# ------------------------------------------------------------
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)

STOP = set(stopwords.words("english"))
LEMM = WordNetLemmatizer()

def clean_text(text: str) -> str:
    """
    ✅ EXACT SAME cleaning as model_training.ipynb
    ✅ Lowercase, remove links, remove symbols
    ✅ Remove stopwords
    ✅ Lemmatization only (NO stemming)
    """
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    cleaned = []
    for w in text.split():
        if w not in STOP:
            lemma = LEMM.lemmatize(w)
            cleaned.append(lemma)
    return " ".join(cleaned)

# ------------------------------------------------------------
# ✅ 4. Load Saved Models
# ------------------------------------------------------------
@st.cache_resource
def load_artifacts():
    models_dir = os.path.join(PROJECT_ROOT, "models")

    tfidf     = joblib.load(os.path.join(models_dir, "tfidf_vectorizer.pkl"))
    emo_model = joblib.load(os.path.join(models_dir, "best_emotion_model.pkl"))
    str_model = joblib.load(os.path.join(models_dir, "best_stress_model.pkl"))
    le_emo    = joblib.load(os.path.join(models_dir, "le_emotion.pkl"))
    le_str    = joblib.load(os.path.join(models_dir, "le_stress.pkl"))

    return tfidf, emo_model, str_model, le_emo, le_str

tfidf, emo_model, str_model, le_emo, le_str = load_artifacts()

# ------------------------------------------------------------
# ✅ 5. Prediction Function (Correct TF-IDF + Cleaning)
# ------------------------------------------------------------
def predict(text: str):
    cleaned = clean_text(text)
    vec = tfidf.transform([cleaned])   # ✅ SAME vectorizer as training

    e_id = emo_model.predict(vec)[0]
    s_id = str_model.predict(vec)[0]

    emotion = le_emo.inverse_transform([e_id])[0]
    stress  = le_str.inverse_transform([s_id])[0]

    return emotion, stress

# ------------------------------------------------------------
# ✅ 6. Avatar Emoji Map
# ------------------------------------------------------------
EMOJI_MAP = {
    "joy": ("😄", "happy"),
    "sadness": ("😔", "sad"),
    "anger": ("😡", "angry"),
    "fear": ("😨", "fear"),
    "love": ("😍", "happy"),
    "surprise": ("😮", "surprise"),
    "anxiety": ("😥", "fear"),
    "depression": ("😞", "sad"),
    "stress": ("😣", "angry"),
    "calm": ("😌", "neutral"),
    "tired": ("😴", "tired"),
    "boredom": ("🥱", "tired"),
    "loneliness": ("😢", "sad"),
    "hopeful": ("🙂", "happy"),
    "frustration": ("😤", "angry"),
}

# ------------------------------------------------------------
# ✅ 7. Streamlit Page Setup
# ------------------------------------------------------------
st.set_page_config(
    page_title="NeuroBeats",
    page_icon="🎧",
    layout="centered"
)

# ------------------------------------------------------------
# ✅ 8. Background Image Loader
# ------------------------------------------------------------
def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

bg_image = get_base64_image(os.path.join(os.path.dirname(__file__), "background.jpg"))

# ------------------------------------------------------------
# ✅ 9. Custom CSS (unchanged)
# ------------------------------------------------------------
st.markdown(
    f"""
    <style>
    html, body, [data-testid="stAppViewContainer"] {{
        background: url("data:image/jpg;base64,{bg_image}");
        background-size: cover;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------
# ✅ 10. UI Content
# ------------------------------------------------------------
st.markdown("<h1 style='text-align:center;color:#00eaff;'>NeuroBeats</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Emotion • Stress • Music Recommendation</p>", unsafe_allow_html=True)

user_text = st.text_area(
    "Tell me how you're feeling:",
    height=120,
    placeholder="E.g., I'm anxious and tired but still hopeful..."
)

go = st.button("Analyze Mood 🎧")

# ------------------------------------------------------------
# ✅ 11. Prediction Handling
# ------------------------------------------------------------
if go and user_text.strip():
    emotion, stress = predict(user_text)
    rec = get_music_recommendation(emotion, stress)

    emoji, css_class = EMOJI_MAP.get(emotion, ("😐", "neutral"))
    st.markdown(f"<h1 style='text-align:center;'>{emoji}</h1>", unsafe_allow_html=True)

    st.success(f"**Emotion:** {emotion.title()}")
    st.info(f"**Stress Level:** {stress.title()}")

    st.markdown("---")

    st.subheader("🎵 Music Recommendation")
    st.write(f"**Genre:** {rec['genre']}")
    st.write(f"**BPM:** {rec['bpm_range']}")
    st.write(f"**Why:** {rec['why']}")

    if rec.get("links"):
        st.markdown(
            f"<a href='{rec['links'][0]}' target='_blank'>🎧 Open Playlist</a>",
            unsafe_allow_html=True
        )

    local_audio = rec.get("local")
    if local_audio and os.path.exists(os.path.join(PROJECT_ROOT, local_audio)):
        st.audio(os.path.join(PROJECT_ROOT, local_audio))

# ------------------------------------------------------------
# ✅ 12. Footer
# ------------------------------------------------------------
st.markdown("<p style='text-align:center; color:#88e0ff;'>© Kaveri S — NeuroBeats</p>", unsafe_allow_html=True)
