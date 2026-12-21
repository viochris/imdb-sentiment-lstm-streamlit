# 🎬 IMDB Movie Review Sentiment Analyzer (LSTM)

![Python](https://img.shields.io/badge/Python-3.9%20to%203.12-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.16.2-FF6F00?logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?logo=keras&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-NLP-3776AB)
![Plotly](https://img.shields.io/badge/Plotly-Charts-3F4F75?logo=plotly&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-success)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://imdb-sentiment-lstm-app.streamlit.app/)

## 📌 Overview
**IMDB Movie Review Sentiment Analyzer** is a Streamlit web application that decides whether a movie review is **Positive** or **Negative**. The decision is made by a **Bidirectional LSTM** neural network that was trained on IMDB movie reviews and that starts from **GloVe** word embeddings. The model runs inside the app itself, so no external AI service and no API key are needed.

The app has two ways of working:
* **Single text input.** The user types or pastes one review and gets the sentiment and a confidence score at once.
* **Batch processing.** The user uploads a CSV or Excel file with many reviews. The app labels every row, shows a preview, draws an interactive dashboard, and offers the results as a CSV download.

An **LSTM** (Long Short-Term Memory) is a type of neural network that reads text one word at a time and remembers what came before. A **Bidirectional** LSTM reads the text twice, once from left to right and once from right to left, so a word is understood together with the words on both sides of it. **Sentiment analysis** is the task of deciding whether a piece of text expresses a positive or a negative opinion.

> 📓 **Training notebook: coming soon.** The notebook in which the model was trained (data preparation, GloVe embeddings, training, and evaluation) will be published in its own repository and linked here.

> 🔗 **Try it live:** [IMDB Sentiment Analyzer on Streamlit Cloud](https://imdb-sentiment-lstm-app.streamlit.app/). No account and no key are needed.

### ✨ At a Glance
* 📝 **Analyze one review.** Type a review in English and click **Analyze Text** to see the sentiment and a confidence score in a green (positive) or red (negative) box.
* 📊 **Analyze thousands of reviews.** Upload a `.csv` or `.xlsx` file that has a column named `review`, and the app labels every row.
* 📈 **Interactive dashboard.** A donut chart shows the share of positive and negative reviews, and a histogram shows how confident the model is.
* ⬇️ **Download the results.** The processed table, with the new `Sentiment` and `Confidence` columns, can be downloaded as a CSV file.
* 🧠 **Runs on its own.** The model and the tokenizer are stored in the repository and loaded once, so there is no external API and no key.
* 🧪 **Sample data included.** A small file, `sample_data/sample_reviews.csv`, lets you try the batch mode right away.
* 🛡️ **Friendly error messages.** Wrong files, missing columns, and prediction problems are shown as clear messages and not as crashes.

---

## ✨ Key Features

### 📝 Single Text Analysis
* **One text box.** A text area labeled "📝 Enter your movie review here:" accepts a review in English.
* **One button.** **Analyze Text** runs the model. A spinner with the message "🧠 Analyzing sentiment... Please wait." is shown while it works.
* **Clear result.** The app repeats the input text and shows the sentiment in a **green box for Positive** or a **red box for Negative**, together with the confidence score as a percentage.
* **Guidance.** While the text box is empty and nothing was clicked, a "Quick Start Guide" explains the two steps. If the button is clicked with an empty box, a warning asks for a review.

### 📊 Batch Processing (CSV or Excel)
* **File upload.** The uploader accepts `.csv` and `.xlsx` files. The file must contain a column named **`review`**. Other columns are allowed and are kept.
* **Validation.** If there is no `review` column, the app shows an error that names the missing column, and nothing is analyzed.
* **One click for everything.** **Analyze Entire Dataset** sends every row of the `review` column through the model. Rows whose review is empty or contains only spaces are removed first, and numbers are converted to text, so the run does not stop on them.
* **Preview.** The app shows the first 5 rows of the processed table, with the confidence formatted as a percentage.
* **Download.** **⬇️ Download Processed CSV** saves the whole table as `sentiment_analysis_results.csv`, without the row index. In this file, the confidence is a number between 0 and 1.
* **Dashboard.** Two charts appear next to each other (see the next section).
* **Results survive reruns.** The result is stored in the session, so clicking the download button does not remove the table or the charts. Uploading a different file, or removing the file, clears the old result.

### 📈 Sentiment Analytics Dashboard
* **Proportion of Sentiments.** A donut chart with the share of Positive (green) and Negative (red) reviews.
* **AI Confidence Distribution.** A histogram with 20 bins that shows how many reviews fall into each confidence range, from 0.0 to 1.0. A tall bar near 1.0 means that the model is sure about many reviews, and bars near 0.5 are reviews that it found hard.
* **Interactive.** Both charts are Plotly charts, so you can hover to see exact values and use the toolbar to zoom or save an image.

### 🧠 The Model in Short
* **Embedding:** 100-dimensional GloVe word vectors for a 5,000-word vocabulary, which are fine-tuned during training.
* **Layers:** a spatial dropout layer, a Bidirectional LSTM with 32 units, a second Bidirectional LSTM with 16 units, and a single sigmoid output neuron.
* **Output:** a number between 0 and 1 (the probability that the review is positive). The app calls a review **Positive** when this number is **0.5 or higher** and **Negative** otherwise.
* **Confidence:** for a Positive review, the confidence is the model's number itself. For a Negative review, it is `1 − number`. It is therefore always between 0.5 and 1.0 and describes how strongly the model leans toward the label that it chose.
* A full table of the model settings is in the section "Model Card".

### 🧹 Text Preprocessing
Before a review reaches the model, `clean_text()` in `function.py` applies the same steps as in training:
1. **Remove links** that start with `http` or `www.`.
2. **Remove HTML tags**, such as `<br />`, which are common in IMDB reviews. They are replaced by a space so that two words are not glued together.
3. **Keep letters only.** Digits, punctuation, and emojis are removed.
4. **Shorten stretched words.** Three or more repeated letters become two ("sooooo" becomes "soo").
5. **Lowercase** the text.
6. **Collapse extra spaces.**
7. **Split into words**, **remove English stopwords** (very common words such as "the" and "is"), and **lemmatize** each remaining word with NLTK's WordNet lemmatizer. In this app the lemmatizer works on nouns, so it turns plurals into singular forms ("movies" becomes "movie").

After cleaning, the text is turned into numbers by the saved tokenizer, and it is padded or cut to exactly **200** positions (padding is added at the start, and long reviews are cut at the end, so the first 200 words are kept).

### ⚡ Performance and Reliability
* **Cached loading.** The model, the tokenizer, and the NLTK word lists are loaded once per server process with `st.cache_resource`, not on every click.
* **Automatic NLTK data.** The first start downloads the two NLTK resources that are missing (`stopwords` and `wordnet`). This needs an internet connection once.
* **Session state.** The batch result lives in `st.session_state.result`, so it stays on the screen while the user clicks other widgets.
* **Detailed error handling.** Prediction, batch processing, and chart drawing each have their own `try` and `except` blocks with specific messages.

---

## 🎯 Context & Problem Statement

Reading and judging reviews by hand does not scale. A film studio, a streaming platform, or a student who wants to know whether people liked a movie may face thousands of free-text opinions. Each point below describes a friction point that this app is designed around.

### 📉 The Problems
1. **Opinions are hidden in free text.** A star rating is easy to count, but the text of a review says more, and nobody can read thousands of them.
2. **Reading takes time and is subjective.** Two people can judge the same review differently, and tired readers make mistakes.
3. **Models are hard to use for non-programmers.** A trained network in a notebook is not something that a manager can try.
4. **Results need a form that people can use.** A list of numbers is not enough. People want a label, a score, a chart, and a file.
5. **Review text is messy.** It contains HTML tags, links, stretched words, and punctuation that confuse a model.

### 💡 The Solution
1. 🤖 **Addressing the volume.** The model labels a review in a fraction of a second, and the batch mode labels a whole file with one click.
2. ⚖️ **Addressing the subjectivity.** The same model and the same rules are applied to every review, so the results are consistent.
3. 🖥️ **Addressing the access.** A web page with a text box and an upload button needs no code and no installation for the user.
4. 📦 **Addressing the form of the results.** The app gives a label, a confidence score, a donut chart, a histogram, and a CSV download.
5. 🧹 **Addressing the messy text.** A cleaning pipeline removes noise and normalizes the words before prediction.

### 🧩 Problem, Solution, and Where It Lives in the Code

| Problem | How the app addresses it | Where to find it |
| :--- | :--- | :--- |
| Too many reviews to read | Batch analysis of a whole file | Section 4 of `app.py` |
| Inconsistent judgments | One model and one pipeline for every review | `analyze_with_lstm` in `function.py` |
| Models are hard to use | Streamlit page with two tabs | Sections 1 to 4 of `app.py` |
| Results are hard to use | Label, confidence, charts, and CSV download | Sections 3 and 4 of `app.py` |
| Messy text | Cleaning pipeline | `clean_text` in `function.py` |

---

## 🛠️ Tech Stack
* **Web app:** Streamlit, which builds the page, the tabs, the text box, the uploader, and the buttons from Python.
* **Deep learning:** TensorFlow 2.16.2 with Keras, which load and run the saved LSTM model.
* **Text processing:** NLTK for the stopword list and the WordNet lemmatizer, and Python's `re` module for the cleaning rules.
* **Data handling:** Pandas for reading and writing tables, and `openpyxl` for Excel files.
* **Charts:** Plotly Express for the donut chart and the histogram.
* **Model files:** `joblib` for the saved tokenizer, and the HDF5 (`.h5`) format for the saved model.

### 🧩 Component Roles

| Layer | Tool | Role |
| :--- | :--- | :--- |
| **Frontend** | Streamlit (tabs, text area, file uploader, buttons, spinner, expanders) | Draws the page and collects the input |
| **State** | `st.session_state` | Keeps the batch result between reruns |
| **Cleaning** | `re`, NLTK (`stopwords`, `WordNetLemmatizer`) | Turns a raw review into clean lowercase words |
| **Tokenizer** | Keras `Tokenizer`, loaded with `joblib` | Turns words into integer numbers with a 5,000-word vocabulary |
| **Padding** | Keras `pad_sequences` | Gives every review the same length of 200 |
| **Model** | Keras `Sequential` model, loaded from `.h5` | Predicts the probability that a review is positive |
| **Tables** | Pandas | Reads the upload, adds the result columns, and exports the CSV |
| **Charts** | Plotly Express | Draws the donut chart and the histogram |
| **Caching** | `st.cache_resource` | Loads the model and the tokenizer once |

---

## 🧬 Model Card

| Item | Value |
| :--- | :--- |
| **Task** | Binary sentiment classification (Positive or Negative) of English movie reviews |
| **Training data** | The "IMDB Dataset of 50K Movie Reviews" (25,000 positive and 25,000 negative reviews) plus **830 synthetic reviews** that were written to be tricky (sarcasm, praise that turns into criticism, and backhanded compliments), 430 labeled positive and 400 labeled negative. In total, 50,830 reviews |
| **Split** | 80% training and 20% testing with a fixed random seed of 42, which gives 40,664 training reviews and 10,166 test reviews |
| **Cleaning** | The pipeline in the section "Text Preprocessing" |
| **Tokenizer** | Keras `Tokenizer` with `num_words=5000` and an out-of-vocabulary token `<OOV>`, fitted on the training part only |
| **Sequence length** | 200 (pre-padding, and cutting at the end) |
| **Embedding** | GloVe 6B, 100 dimensions (400,000 vectors). 4,998 of the vocabulary words were found in GloVe and 1 was not. The embedding layer is trainable |
| **Network** | Embedding → SpatialDropout1D (0.3) → Bidirectional LSTM (32 units, dropout 0.5, recurrent dropout 0.3, returns the full sequence) → Bidirectional LSTM (16 units, dropout 0.5, recurrent dropout 0.2) → Dense (1 unit, sigmoid, L2 regularization 0.01) |
| **Parameters** | 544,449 in total (500,000 of them in the embedding layer) |
| **Training** | Adam optimizer, binary cross-entropy loss, up to 25 epochs, batch size 64, 20% of the training data held out for validation, and early stopping on the validation loss with a patience of 3 epochs |
| **Training run** | Training stopped after 14 epochs, and the weights of the best epoch (epoch 11, validation loss 0.3118, validation accuracy 87.83%) were restored |
| **Reported test result** | **88.18% accuracy** and a test loss of 0.3114 on the 10,166 test reviews |
| **Hard sentences** | On 8 hand-written tricky sentences, the training notebook reported 6 correct predictions. The mistakes were sentences that start negative and end positive |
| **Saved files** | `models/model_sentiment_lstm.h5` (the network) and `models/IMDB_Sentiment_Tokenizer.joblib` (the tokenizer) |

> ℹ️ The training numbers in this table come from the training notebook, which is not published yet (see "coming soon" above). The layer settings and the parameter count in the table were also checked directly in the saved model file. In addition, the scores that the saved model gives to the 8 hand-written sentences match the scores printed in the notebook exactly (to six decimal places), which confirms that `models/model_sentiment_lstm.h5` is the model that was trained in the notebook.

> 🔎 **Independent sanity check.** As an extra check, the saved model was run on the 2,000 reviews of NLTK's `movie_reviews` corpus, which is a different collection of IMDB reviews. It reached **81.70% accuracy** there. Those reviews are longer and come from another collection, so this number is lower than the notebook's result. Read it as a sanity check, not as a benchmark.

---

## 🚀 How It Works
1.  **Start.** The app loads the tokenizer and the model once, and downloads the missing NLTK word lists if necessary.
2.  **Input.** The user types one review, or uploads a file with a `review` column.
3.  **Clean.** Each review goes through the cleaning pipeline.
4.  **Encode.** The tokenizer turns the cleaned words into numbers, and the sequence is padded or cut to length 200.
5.  **Predict.** The LSTM returns a number between 0 and 1 for each review.
6.  **Decide.** A number of 0.5 or higher means Positive, otherwise Negative. The confidence is the number for Positive and `1 − number` for Negative.
7.  **Show.** The app displays the result, and in the batch mode also the preview, the download button, and the charts.

### 🔎 The Workflow in Detail

**Single review**
1.  The user types a review and clicks **Analyze Text**.
2.  If the box is empty, a warning appears and nothing runs.
3.  Otherwise a spinner appears, and `analyze_with_lstm([text])` returns the probability.
4.  The app shows the input text, the sentiment, and the confidence in a green or red box.
5.  Errors are mapped to a specific message (see "Messages & Troubleshooting").

**Batch file**
1.  The user uploads a `.csv` or `.xlsx` file. Any earlier result is cleared.
2.  The app reads the file into a table. If there is no `review` column, it shows an error and stops. Otherwise it removes the rows whose review is empty or only spaces, and if no row is left, it shows a warning and stops.
3.  The **Analyze Entire Dataset** button appears. When it is clicked, the whole `review` column is converted to text and sent to the model in one call (Keras processes it in batches of 32 internally).
4.  Two new columns are added: `Sentiment` and `Confidence`.
5.  The table is saved in session state, so it stays after other clicks.
6.  The app shows the first 5 rows, the download button, and the two charts.

### 🔄 Application Flowchart

```mermaid
flowchart TD
    A["App starts: load tokenizer and LSTM model once, download missing NLTK data"] --> B{"Which tab?"}
    B -- "Single Text Input" --> C["User types a review and clicks Analyze Text"]
    B -- "Batch Processing" --> D["User uploads a CSV or Excel file"]
    C --> E{"Text box empty?"}
    E -- "Yes" --> F["Show warning: please enter a review"]
    E -- "No" --> G["Clean text, tokenize, pad to 200, predict"]
    D --> H{"Column review exists?"}
    H -- "No" --> I["Show error: invalid dataset"]
    H -- "Yes" --> J["User clicks Analyze Entire Dataset"]
    J --> G
    G --> K{"Probability 0.5 or higher?"}
    K -- "Yes" --> L["Positive, confidence = probability"]
    K -- "No" --> M["Negative, confidence = 1 minus probability"]
    L --> N["Single: green box. Batch: add columns, preview, download, charts"]
    M --> N
```

### 🧭 Interface Walkthrough
The page uses a centered layout. The browser tab is titled "IMDB Sentiment AI" with a clapperboard icon, and the page heading reads "🎬 IMDB Movie Review Sentiment Analyzer". A short welcome text explains that reviews are judged as **Positive** or **Negative** by a custom-trained **LSTM** neural network. Below it are two tabs.

**Tab 1: 📝 Single Text Input**
* A text area ("📝 Enter your movie review here:") with a placeholder example and a help tooltip.
* The full-width **Analyze Text** button.
* The result area: "📊 Analysis Result", the repeated input text, and the green or red sentiment box.
* The "Quick Start Guide" or a warning, depending on the state.

**Tab 2: 📊 Batch Processing (CSV/Excel)**
* A file uploader ("📂 Upload your dataset (CSV or Excel)") with a tooltip that names the required `review` column.
* The full-width **Analyze Entire Dataset** button, after a valid file is uploaded.
* "📊 Batch Analysis Result" with a preview of the first 5 rows and the **⬇️ Download Processed CSV** button.
* "📈 Sentiment Analytics Dashboard" with the donut chart on the left and the histogram on the right.

### 🔁 Session Behavior Worth Knowing
* Only the **batch result** is kept in session state. The result of a single review is shown right after the click and is not stored.
* Uploading a new file, or removing the file, **clears** the old batch result.
* Refreshing the page clears everything.
* Each browser tab has its own session, so the results of different visitors do not mix.

---

## 📦 Installation & Usage

### 📋 Prerequisites
* **Python 3.9 to 3.12.** The app was checked with Python 3.12. TensorFlow 2.16.2 does not support Python 3.13.
* **pip.**
* **An internet connection at the first start**, so that NLTK can download its `stopwords` and `wordnet` word lists. A key or an account is not needed.
* **About 3 GB of free disk space and enough memory.** The installed libraries, mostly TensorFlow, take about 2.5 GB.

### 🛠️ Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/viochris/imdb-sentiment-lstm-streamlit.git
    cd imdb-sentiment-lstm-streamlit
    ```
2.  **Create and activate a virtual environment (recommended):**
    ```bash
    python -m venv venv
    # On Windows
    .\venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```
3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Run the application:**
    ```bash
    streamlit run app.py
    ```
5.  **Open it in the browser:** Streamlit usually opens `http://localhost:8501` by itself. The first start takes longer, because TensorFlow is imported, the model is loaded, and NLTK data may be downloaded.

> ℹ️ **Note:** `requirements.txt` lists ten packages, all pinned to exact versions: `streamlit` (1.40.2), `pandas` (2.2.3), `openpyxl` (3.1.5), `plotly` (5.24.1), `nltk` (3.9.1), `joblib` (1.4.2), `tensorflow` (2.16.2), `keras` (3.10.0), `dill` (0.3.9), and `pyarrow` (17.0.0). Keep these versions. `keras` 3.10.0 is the version that saved the model file. `dill` must be installed, because the saved tokenizer file refers to it, and loading fails without it. `pyarrow` is used by Streamlit to show tables. `app.py` imports its helpers from `function.py`, and `function.py` loads the files in `models/` with relative paths, so start the app from the project folder.

### 🗂️ Project Structure

```text
imdb-sentiment-lstm-streamlit/
├── app.py                  # Streamlit page: tabs, inputs, results, dashboard, error handling
├── function.py             # Model loading, text cleaning, prediction, and session helpers
├── requirements.txt        # Python dependencies (pinned)
├── LICENSE                 # MIT license
├── models/
│   ├── model_sentiment_lstm.h5            # Trained Bidirectional LSTM model
│   └── IMDB_Sentiment_Tokenizer.joblib    # Fitted Keras tokenizer (5,000-word vocabulary)
├── sample_data/
│   └── sample_reviews.csv  # 20 example reviews for the batch mode
├── assets/                 # Screenshots used in this README
│   ├── home_ui.png
│   ├── single_positive.png
│   ├── single_negative.png
│   ├── batch_upload.png
│   ├── batch_result.png
│   └── batch_dashboard.png
└── README.md
```

### 🚀 Usage Guide

**Analyze one review**
1.  Open the **📝 Single Text Input** tab.
2.  Type or paste a movie review in English.
3.  Click **Analyze Text**.
4.  Read the sentiment and the confidence score in the green or red box.

**Analyze a file**
1.  Prepare a `.csv` or `.xlsx` file with a column named `review`. You can start with `sample_data/sample_reviews.csv`.
2.  Open the **📊 Batch Processing (CSV/Excel)** tab and upload the file.
3.  Click **Analyze Entire Dataset**.
4.  Read the preview, the donut chart, and the histogram.
5.  Click **⬇️ Download Processed CSV** to save the full table.

---

## 📏 Data Rules

* **Required column:** the file must have a column named exactly **`review`** (in lowercase). The other columns are kept and appear in the downloaded file.
* **File types:** `.csv` and `.xlsx`. For Excel files, only the **first sheet** is read.
* **Language:** English. Words in other languages are mostly removed or unknown to the model, so the result is not reliable.
* **Text only in the `review` column:** numbers are converted to text. Rows whose review is empty or contains only spaces are removed before the analysis, so they do not appear in the results or in the downloaded file, and the result can have fewer rows than the uploaded file.
* **Length:** only the first **200** words of a review (after cleaning) are used.
* **Size:** the whole file is read into memory and analyzed in one call. Very large files can run out of memory. Split them into smaller files.
* **Sample file:** `sample_data/sample_reviews.csv` has 20 reviews: 7 clearly positive, 7 clearly negative, and 6 with mixed opinions that are harder for the model.

---

## 💡 Best Practices & FAQ

* **What does the confidence score mean?**
    It is how strongly the model leans toward the label that it chose, between 50% and 100%. It is **not** a guarantee that the label is right, and it is not a calibrated probability of being correct. A value close to 50% means that the model is unsure.

* **Why is a mixed review labeled so firmly?**
    The model has only two outputs and no "Neutral" or "Mixed" option. A review with both praise and criticism still gets a Positive or a Negative label, and the model can be very sure about it even when a person would call it mixed.

* **Which reviews are hard for the model?**
    Sarcasm, reviews that start negative and end positive (or the other way around), and long, balanced reviews. These are also the kinds of sentences that the model got wrong in its own tests.

* **Does it work in other languages?**
    No. The model, the stopword list, and the lemmatizer are for English.

* **Why is the first start slow?**
    TensorFlow has to be imported, the model and the tokenizer are loaded from disk, and NLTK may download two word lists. After that, the loaded objects are cached.

* **Why is my confidence in the downloaded file a number like 0.93 and not 93%?**
    The preview formats the number as a percentage for reading. The CSV keeps the plain number between 0 and 1, which is easier to use in other tools.

* **Can I analyze the same file again?**
    Yes. Click **Analyze Entire Dataset** again. Uploading a different file clears the old result.

* **Is my text sent to an outside service?**
    No. The prediction runs inside the app, and no external AI service is used. The text only goes to the server that runs the app. The only internet access that the code needs is the one-time NLTK download of two word lists.

* **Is the model good enough for important decisions?**
    No. It is a learning and portfolio project. Its reported accuracy is about 88% on its own test data, and it can be wrong, especially on sarcasm, mixed opinions, and text that is not about movies.

---

## 🔔 Messages & Troubleshooting

### 📋 Messages on the Page
| Message | Meaning |
| :--- | :--- |
| 💡 Quick Start Guide | Shown while the text box is empty and nothing was clicked |
| ⚠️ Action Required: Please enter a movie review before clicking the analyze button. | **Analyze Text** was clicked with an empty box |
| 🧠 Analyzing sentiment... Please wait. | The single review is being analyzed |
| Sentiment: Positive (green box) or Sentiment: Negative (red box), with the confidence score | The result of a single review |
| ❌ Invalid dataset! Could not find a column named 'review'. | The uploaded file has no `review` column |
| ⚠️ No valid reviews found in the 'review' column after removing empty rows. | Every review in the file is empty, so there is nothing to analyze and no analysis button is shown |
| ⏳ Analyzing entire dataset... Please do not close this page. | The batch analysis is running |

### 🛑 Error Messages and What to Do
| Message | Likely cause | What to do |
| :--- | :--- | :--- |
| ❌ **Value Error** | An invalid shape or value reached the model | Check the contents of the `review` column |
| ❌ **Type Error** | The input is not in the expected format | Check that the column holds text |
| ❌ **Index Error** | The model returned an unexpected result | Try again with a shorter text or a smaller file |
| ❌ **Key Error** | A required column or key is missing | Check the column names of the file |
| ❌ **Attribute Error** | An internal object is missing a property | Refresh the page and try again |
| ❌ **Runtime Error** | The machine learning engine failed | Refresh the page and try again |
| ❌ **Out of Memory** | The text or the file is too large for the server | Use a shorter review, or split the file into smaller files |
| ❌ **Unexpected System Error** | Any other problem | Read the technical details in the message |
| ❌ **Display Error** | The dashboard could not be drawn | Use the download button and look at the results in another tool |

### 🩺 Common Problems
* **The Analyze Entire Dataset button does not appear.** The uploaded file has no `review` column, or no file is uploaded. Read the error message under the uploader.
* **The result has fewer rows than my file.** Rows with an empty `review` (an empty cell or only spaces) are removed before the analysis, because there is no text to judge. Compare the number of rows to find them. If every row is empty, the app shows the warning "No valid reviews found in the 'review' column after removing empty rows" and does not offer the analysis button.
* **My Excel data is not found.** Only the first sheet of an Excel file is read. Move the data to the first sheet.
* **The table disappeared after I uploaded another file.** This is intended. A new upload clears the old result.
* **The results look wrong for my text.** Check that the text is in English and about movies, and look at the confidence. Values close to 50% mean that the model is unsure.
* **The app is slow on the first click.** The first prediction may be slower, because TensorFlow prepares itself.

---

## 🔐 Privacy at a Glance

| Item | Leaves the app? | Where it lives |
| :--- | :--- | :--- |
| The review text you type | No. It is processed inside the app | In memory during the prediction |
| The file you upload | No. It is read in memory and analyzed by the local model | In the session of your browser tab |
| The results | No | In the session of your browser tab. The download is a file that you save |
| The NLTK word lists | They are downloaded once from the NLTK data server | On the server that runs the app |

The app has no login, no database, and no external AI service, and it does not write your data to disk.

---

## 🧱 Code Walkthrough

### 📄 `app.py`, Section by Section

| Section | Name in the code | What it does |
| :--- | :--- | :--- |
| 0 | Required libraries & dependencies | Imports Pandas, Plotly Express, Streamlit, and the helpers from `function.py` |
| 1 | Page configuration & session state | Sets the title, the icon, and the centered layout, draws the heading and the introduction, and prepares the session state |
| 2 | Main layout: tabs for different input methods | Creates the two tabs |
| 3 | Tab 1: single text input analysis | Draws the text box and the button, runs the prediction, shows the colored result, and handles errors |
| 4 | Tab 2: batch processing | Handles the upload and the validation, runs the batch prediction, stores the result, and draws the preview, the download button, and the two charts |

### 🧰 `function.py`, Section by Section

| Part | What it does |
| :--- | :--- |
| `MAX_LENGTH = 200` | The sequence length. It must match the one used in training |
| `load_all_model()` | Cached. Downloads missing NLTK data, then loads the tokenizer and the model |
| Global objects | `tokenizer`, `model_lstm`, the stopword set, and the lemmatizer, created once |
| `clean_text(text)` | The cleaning pipeline described above |
| `analyze_with_lstm(target)` | Cleans a list of texts, turns them into padded sequences, and returns the model's probabilities |
| `init_state()` | Creates `st.session_state.result` as `None` |
| `clear_status()` | Sets `result` back to `None`. It is called when the uploaded file changes |

---

## 📷 Gallery

This gallery shows the app in six screenshots: the landing page, a positive and a negative single review, and the three parts of the batch mode (upload, result, and dashboard). Each image has a short explanation of what it shows and what is happening in it.

### 1. 🏡 Landing Page
![Home UI](assets/home_ui.png)
*The first tab, **📝 Single Text Input**, right after the app opens. The page shows the heading "🎬 IMDB Movie Review Sentiment Analyzer" and a welcome text that says that reviews are judged as **Positive** or **Negative** by a custom-trained **LSTM** neural network. Below it are the two tabs, the text area with the placeholder "Type a review in English (e.g., 'The cinematography was absolutely fantastic!')", the **Analyze Text** button, and the blue **Quick Start Guide** with its two steps.*

### 2. 😊 Single Review: Positive
![Single Positive](assets/single_positive.png)
*A positive review, "An absolute masterpiece. The acting was superb and the story kept me hooked from start to finish", was typed and analyzed. Under "📊 Analysis Result", the app repeats the input text and shows a **green box** with **Sentiment: Positive** and **Confidence Score: 91.40%**.*

### 3. 😞 Single Review: Negative
![Single Negative](assets/single_negative.png)
*A negative review, "This movie was a complete waste of time. The story made no sense and the acting was wooden", was typed and analyzed. The app shows a **red box** with **Sentiment: Negative** and **Confidence Score: 82.86%**. For a Negative review, the confidence is the model's score for the Negative side, which is one minus its output number.*

### 4. 📂 Batch Mode: Upload
![Batch Upload](assets/batch_upload.png)
*The second tab, **📊 Batch Processing (CSV/Excel)**. The uploader accepts `CSV` and `XLSX` files with a limit of 200 MB per file. The included `sample_reviews.csv` (1.6 KB) was uploaded, and the full-width **Analyze Entire Dataset** button has appeared. The click on this button starts the analysis of every row.*

### 5. 📋 Batch Mode: Result and Download
![Batch Result](assets/batch_result.png)
*After the analysis, "📊 Batch Analysis Result" previews the first 5 rows of the processed table. The table has the original `review` column and the two new columns, `Sentiment` and `Confidence`. In this preview, all five reviews are Positive, with confidences of 91.40%, 86.73%, 93.45%, 91.26%, and 93.82%. The first row is the same review as in the single-review example, and it gets the same score. Under the table, the **⬇️ Download Processed CSV** button saves the whole table.*

### 6. 📈 Batch Mode: Dashboard
![Batch Dashboard](assets/batch_dashboard.png)
*The "📈 Sentiment Analytics Dashboard" for the 20 sample reviews. The donut chart, "Proportion of Sentiments", shows **55% Positive (green)** and **45% Negative (red)**, which is 11 and 9 reviews. The histogram, "AI Confidence Distribution", shows how many reviews fall into each confidence range. In this sample, the confidences lie between about 0.70 and 0.94, and the tallest bar (4 reviews) is near 0.90.*

---

## ⚠️ System Limitations

### 🏗️ Architectural Limitations
* **English only.** The cleaning rules remove every character that is not an English letter, and the vocabulary is English.
* **Two classes only.** There is no Neutral class. Every review is forced into Positive or Negative.
* **Vocabulary of 5,000 words.** Less common words become an "unknown" token, so the model cannot use them.
* **Only the first 200 words count.** A long review is cut at the end, so an opinion at the end of a long review can be missed.
* **Whole file in memory.** A large upload is read and analyzed in one call, which can exhaust the memory of a small server.
* **Only the first Excel sheet is read.** Other sheets are ignored.
* **Empty reviews are dropped, not labeled.** Rows with an empty review are removed from the result, so the output can have fewer rows than the input, and the original row positions are not kept.
* **Preview shows five rows.** The dashboard uses the whole result, but the table on the page shows only the first 5 rows. Use the download for all rows.
* **No stored history.** Results are lost when the page is refreshed.
* **Heavy dependencies.** TensorFlow makes the first start slow and needs a lot of disk space and memory.
* **Pinned versions.** The app depends on specific versions of TensorFlow and Keras to load the saved model file. The `.h5` file is a legacy Keras format.
* **NLTK download at the start.** The first start needs internet access to get two word lists.

### 🔬 Model Limitations
* **Not perfect.** The reported accuracy is about 88% on the notebook's own test data, so roughly one review in eight can be labeled wrongly. On another collection of IMDB reviews, a sanity check gave about 82%.
* **Sarcasm and reversals.** The model can be fooled by praise that turns into criticism, sarcasm, and sentences that start negative and end positive.
* **Domain.** The model was trained on movie reviews. Text about other topics, such as products or services, can be misjudged.
* **Training data effects.** The training data contains 830 synthetic reviews that follow similar patterns. They are only about 1.6% of the data, but they are written in a repeated style, and a random split puts similar sentences in both the training and the test part.
* **Confidence is not accuracy.** A high confidence does not guarantee a correct label.
* **Lemmatizer behavior.** The lemmatizer treats every word as a noun, so it changes plurals ("movies" to "movie") but does not turn verb forms such as "running" into "run".

---

## 🔮 Future Work
* **Publish the training notebook** in its own repository and link it from this README (coming soon).
* **A Neutral class** or a "mixed" label for reviews with both praise and criticism.
* **Keep empty rows** in the output with a "No text" label, so that the row count stays the same.
* **Show all rows** of the result with paging, and let the user choose the preview size.
* **Choose the Excel sheet** and the name of the text column in the interface.
* **Explain the prediction** by highlighting the words that pushed the score up or down.
* **Support more languages** with a multilingual model.
* **Use the native Keras format** (`.keras`) instead of the legacy `.h5` format.
* **Model comparison** with other architectures on the same data.

---

## ☁️ Deployment Notes
The live demo runs on **Streamlit Community Cloud**. To deploy your own copy:
1. Put the whole project folder, including `models/`, in a GitHub repository.
2. Create a new app on Streamlit Community Cloud, choose the repository and the branch, and set `app.py` as the main file.
3. Choose **Python 3.12 or an earlier supported version (3.9 to 3.12)**, because TensorFlow 2.16.2 does not support Python 3.13.
4. Deploy. The first build takes a while, because TensorFlow is large. The first start also downloads two NLTK word lists.

The model files are about 10 MB in total, so they fit in an ordinary GitHub repository without special storage.

---

## 🔗 Related Projects
| Project | What it does |
| :--- | :--- |
| 📓 **IMDB Sentiment LSTM Notebook** | The notebook that trained this model. **Coming soon** |
| [InsightSQL Basic](https://github.com/viochris/InsightSQL-Simple) | Ask a SQLite database questions in plain language with a LangChain SQL agent |
| [InsightSQL ReAct Engine](https://github.com/viochris/InsightSQL-ReAct-Engine) | The upgraded SQL assistant with memory and a language selector |
| [InsightData](https://github.com/viochris/insight-data-ai-analyst) | Analyze CSV, Excel, and Google Sheets data with an AI agent that draws charts |
| [Auto-README Generator](https://github.com/viochris/auto-readme-generator) | Generate a README from Python files and notebooks with a CrewAI pipeline |

---

## 📚 Glossary
* **Sentiment analysis:** Deciding whether a text expresses a positive or a negative opinion.
* **LSTM (Long Short-Term Memory):** A neural network that reads a sequence one step at a time and keeps a memory of what it has read.
* **Bidirectional LSTM:** An LSTM that reads the sequence in both directions and combines the two views.
* **Word embedding:** A list of numbers (a vector) that represents a word, in which similar words have similar numbers.
* **GloVe:** A set of pretrained word embeddings from Stanford. This project uses the 100-dimensional version.
* **Tokenizer:** A tool that turns words into integer numbers by using a vocabulary.
* **OOV (out of vocabulary):** A word that is not in the vocabulary. It is replaced by a special `<OOV>` token.
* **Padding:** Adding zeros so that every sequence has the same length.
* **Stopwords:** Very common words, such as "the" and "is", that carry little meaning for sentiment.
* **Lemmatization:** Reducing a word to its base form, such as "movies" to "movie".
* **Sigmoid:** A function that squeezes a number into the range between 0 and 1. It is used for the final output.
* **Threshold:** The cut-off value. Here it is 0.5: from 0.5 up is Positive.
* **Confidence:** In this app, how far the model's number is from the cut-off, shown as the probability of the chosen label.
* **Early stopping:** Stopping training when the validation loss no longer improves.
* **Session state:** The temporary memory that Streamlit keeps for one open browser tab.

---

## 📜 License
This project is released under the **MIT License**. See the `LICENSE` file for details.

---
**Author:** [Silvio Christian, Joe](https://www.linkedin.com/in/silvio-christian-joe)

*"Turning thousands of opinions into one clear signal."*
