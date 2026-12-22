# ==============================================================================
# 0. REQUIRED LIBRARIES & DEPENDENCIES
# ==============================================================================
# --- Standard Libraries ---
import re

# --- Third-Party Utility Libraries ---
import joblib
import nltk

# --- Web Dashboard Framework ---
import streamlit as st

# --- Natural Language Processing (NLP) ---
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# --- Deep Learning & AI Models ---
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences


# ==============================================================================
# 1. GLOBAL CONFIGURATIONS
# ==============================================================================
# Define the maximum sequence length for the LSTM model padding.
# This must strictly match the sequence length used during the model's training phase
# to avoid shape mismatch errors during prediction.
MAX_LENGTH = 200


# ==============================================================================
# 2. CACHED MODEL LOADING
# ==============================================================================
# Apply Streamlit's @st.cache_resource decorator to prevent repetitive loading.
# Since Streamlit re-runs the entire script upon every user interaction,
# caching ensures the LSTM model, tokenizer, and NLTK downloads
# are executed only once, saving significant memory and execution time.
@st.cache_resource(show_spinner=False)
def load_all_model():
    # Dynamically check for required NLTK corpora and download them if missing.
    # This prevents the app from crashing on a new machine while avoiding redundant downloads.
    for nltk_packet in ["stopwords", "wordnet"]:
        try:
            nltk.data.find(f"corpora/{nltk_packet}")
        except LookupError:
            nltk.download(nltk_packet, quiet=True)

    # Load the custom tokenizer built for the LSTM model from the 'models/' directory.
    # This object is responsible for converting text into the exact integer sequences the LSTM expects.
    tokenizer = joblib.load("models/IMDB_Sentiment_Tokenizer.joblib")

    # Load the compiled LSTM neural network architecture and its trained weights from the 'models/' directory.
    model_lstm = load_model("models/model_sentiment_lstm.h5")

    return tokenizer, model_lstm


# ==============================================================================
# 3. GLOBAL INITIALIZATIONS
# ==============================================================================
# Execute the cached loading function and assign the objects to global variables.
tokenizer, model_lstm = load_all_model()

# Initialize NLP text processing objects globally so they are ready to be used by the cleaning function.
# Stopwords remove common meaningless words (e.g., 'the', 'and'),
# while the Lemmatizer reduces words to their singular base form (e.g., 'movies' -> 'movie').
# Negation words are kept because they reverse the meaning (e.g., 'not good').
stop_words = set(stopwords.words("english")) - {"no", "not", "nor"}
lemmatizer = WordNetLemmatizer()


# ==============================================================================
# 4. TEXT PREPROCESSING FUNCTION
# ==============================================================================
def clean_text(text: str) -> str:
    """
    Cleans and preprocesses raw text data before feeding it into the LSTM model.
    This pipeline removes noise (URLs, HTML tags, punctuation), normalizes the text,
    removes stopwords, and lemmatizes the remaining words to reduce the vocabulary size.
    """
    # 1. Expand negation contractions before punctuation is removed (e.g., "isn't" becomes "is not").
    # Without this, "isn't" turns into "isn t" and the negation is lost.
    text = text.replace("’", "'")
    text = re.sub(r"\bcan't\b", "can not", text, flags=re.IGNORECASE)
    text = re.sub(r"\bwon't\b", "will not", text, flags=re.IGNORECASE)
    text = re.sub(r"n't\b", " not", text, flags=re.IGNORECASE)

    # 2. Remove URLs and website links.
    # Links usually carry no sentiment value and only add noise to the model's vocabulary.
    text = re.sub(r"http\S+|www\.\S+", "", text)

    # 3. Remove HTML tags (e.g., '<br />').
    # IMDB reviews often contain raw HTML. We replace them with a space instead of
    # an empty string to prevent accidentally merging two separate words together.
    text = re.sub(r"<.*?>", " ", text)

    # 4. Remove all non-alphabetical characters.
    # This strips out numbers, emojis, and punctuation marks, leaving only letters (a-z, A-Z) and spaces.
    text = re.sub(r"[^a-zA-Z\s]", " ", text)

    # 5. Normalize elongated words (e.g., 'sooooo' becomes 'soo', 'greaaaat' becomes 'greaat').
    # This reduces out-of-vocabulary (OOV) words by capping consecutive repeating characters to a maximum of two.
    text = re.sub(r"(.)\1{2,}", r"\1\1", text)

    # 6. Convert the entire text to lowercase for case-insensitivity.
    # We also strip any leading or trailing whitespaces from the string.
    text = text.lower().strip()

    # 7. Remove multiple consecutive spaces.
    # The previous regex replacements often leave behind double or triple spaces.
    # This ensures only a single space exists between words.
    text = re.sub(r"\s+", " ", text)

    # 8. Tokenize the cleaned string into a list of individual words.
    words = text.split()

    # 9. Filter stopwords and apply Lemmatization.
    # - It skips words that are in the 'stop_words' set (meaningless filler words like 'the', 'is').
    # - It applies the WordNetLemmatizer (noun mode by default) to convert words to their singular base form (e.g., 'movies' -> 'movie').
    # NOTE: Ensure 'stop_words' and 'lemmatizer' are initialized globally before this function runs.
    cleaned_text = [lemmatizer.lemmatize(word) for word in words if word not in stop_words]

    # 10. Reconstruct the list of cleaned, base-form words back into a single continuous string.
    return " ".join(cleaned_text)


# ==============================================================================
# 5. PREDICTION FUNCTION
# ==============================================================================
# Define the inference function for the LSTM model.
# It takes raw text, cleans it, converts it to numerical sequences, pads it to uniform length,
# and finally feeds it to the neural network for probability prediction.
def analyze_with_lstm(target, tokenizer=tokenizer, model=model_lstm):
    # Apply the text cleaning function to each item in the target list.
    # Note: 'clean_text' is defined above in this module.
    cleaned_text = [clean_text(text) for text in target]

    # Convert the cleaned strings into numerical sequences based on the vocabulary.
    cleaned_text_seq = tokenizer.texts_to_sequences(cleaned_text)

    # Enforce uniform input shape by padding short sequences with zeros at the beginning ("pre")
    # and truncating excessively long sequences at the end ("post").
    cleaned_text_padded = pad_sequences(
        cleaned_text_seq,
        maxlen=MAX_LENGTH,
        padding="pre",
        truncating="post"
    )

    # Note: We do not explicitly define 'batch_size' here because Keras/TensorFlow's
    # model.predict() automatically uses a default batch_size of 32.
    # It efficiently handles the batching mechanism under the hood.
    return model.predict(cleaned_text_padded)


# ==============================================================================
# 6. SESSION STATE MANAGEMENT
# ==============================================================================
def init_state():
    """
    Initializes the necessary Streamlit session state variables.
    This function must be called at the top of the main script.
    It ensures that the 'result' key exists in the session state
    upon the first load of the application, preventing KeyErrors
    when the UI tries to check if results exist.
    """
    # Check if 'result' is already in the session state to avoid overwriting it
    if "result" not in st.session_state:
        st.session_state.result = None


def clear_status():
    """
    Clears the current analysis results from the Streamlit session state.
    This function is typically used as an 'on_change' callback triggered by
    input widgets (e.g., when a user uploads a new CSV/Excel file).
    It resets the UI and prevents stale data from displaying on the dashboard.
    """
    # Force the result back to None, which will hide the charts and data tables
    st.session_state.result = None
