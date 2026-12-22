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

**IMDB Movie Review Sentiment Analyzer** is a Streamlit web application that decides whether a movie review is **Positive** or **Negative**. The decision is made by a **Bidirectional LSTM** neural network that was trained on IMDB movie reviews and that starts from pretrained **GloVe** word embeddings. The model and its tokenizer are stored in the repository and run inside the app itself, so the app needs no external AI service, no API key, and no account.

The app has two ways of working. In the **single text mode**, the user types or pastes one review and receives the sentiment and a confidence score within a moment. In the **batch mode**, the user uploads a CSV or Excel file with many reviews. The app labels every row, shows a preview of the result, draws an interactive dashboard, and offers the whole result as a CSV download. Both modes use exactly the same cleaning pipeline and the same model, so a review gets the same result whichever way it is analyzed.

The project was built as a course assignment about deep learning for text, and it covers the whole path from data to a working product: the data was prepared and cleaned, a neural network was trained and evaluated, and the trained model was wrapped in a web interface that anyone can use without writing code.

A few terms that are used throughout this document:
* **Sentiment analysis** is the task of deciding whether a piece of text expresses a positive or a negative opinion.
* An **LSTM** (Long Short-Term Memory) is a type of neural network that reads text one word at a time and keeps a memory of what it has read. This memory lets it understand a word in the context of the words that came before it.
* A **Bidirectional** LSTM reads the text twice, once from left to right and once from right to left, and combines the two readings. A word is then understood together with the words on both sides of it.
* A **word embedding** is a list of numbers (a vector) that represents a word. Words with a similar meaning get similar numbers. **GloVe** is a well-known set of such vectors that was trained on a very large amount of text.

> 📓 **Training notebook: coming soon.** The notebook in which the model was trained (data preparation, GloVe embeddings, training, and evaluation) will be published in its own repository and linked here.

> 🔗 **Try it live:** [IMDB Sentiment Analyzer on Streamlit Cloud](https://imdb-sentiment-lstm-app.streamlit.app/). No account and no key are needed.

### ✨ At a Glance

* 📝 **Analyze one review in a moment.** Type or paste a review in English, click **Analyze Text**, and the app shows the sentiment together with a confidence score. A positive result appears in a green box and a negative result in a red box, so the answer can be read at a glance. The text that was analyzed is repeated above the result, so there is no doubt about what was judged.
* 📊 **Analyze thousands of reviews with one click.** Upload a `.csv` or `.xlsx` file that has a column named `review`. The app labels every row, keeps all your other columns, and adds two new columns: `Sentiment` and `Confidence`. This is useful for a spreadsheet of audience comments, survey answers, or reviews that were collected from a website.
* 📈 **A dashboard that explains the result.** A donut chart shows the share of positive and negative reviews, and a histogram shows how confident the model is across the whole file. Together they answer two questions at once: "what did people say?" and "how sure is the model?".
* ⬇️ **A result that you can take away.** The processed table can be downloaded as a CSV file, with the original columns, the sentiment, and the confidence, and the file can be opened in Excel, Google Sheets, or any other tool.
* 🧠 **Self-contained model.** The model and the tokenizer are loaded once from the `models/` folder. No request leaves the app for the prediction, so the app also works with text that you would not want to send to an outside service.
* 🧪 **Sample data included.** The file `sample_data/sample_reviews.csv` has 20 example reviews (7 clearly positive, 7 clearly negative, and 6 mixed ones), so you can try the batch mode in seconds.
* 🛡️ **Friendly error handling.** A missing column, an empty file, a text that the model cannot process, and a failed chart each produce a clear message that tells you what to do, and not a crash.

---

## ✨ Key Features

### 📝 Single Text Analysis

The first tab, **📝 Single Text Input**, is meant for quick checks. It contains one text area labeled "📝 Enter your movie review here:" with a placeholder example, and one full-width **Analyze Text** button.

* **What happens when you click.** If the text area is empty, the app shows a warning that asks you to enter a review, and nothing else happens. Otherwise, a spinner with the message "🧠 Analyzing sentiment... Please wait." appears while the review is cleaned, converted to numbers, and sent through the model. This normally takes a fraction of a second after the first call.
* **What you see afterward.** Under the heading "📊 Analysis Result", the app repeats your text in italics and shows the result in a colored box: green for **Positive** and red for **Negative**. The box contains the sentiment and the **Confidence Score** as a percentage with two decimals, for example `91.40%`.
* **Guidance for new users.** While the text area is empty and no button has been clicked, a blue **Quick Start Guide** explains the two steps: type an English movie review, and click **Analyze Text**.
* **Nothing is stored.** The result of a single review is shown right after the click and is not kept in session state. If you click another widget, the result disappears, which keeps this tab simple and private.

### 📊 Batch Processing (CSV or Excel)

The second tab, **📊 Batch Processing (CSV/Excel)**, is meant for larger collections of reviews.

* **Upload.** The file uploader accepts `.csv` and `.xlsx` files up to the limit that Streamlit shows (200 MB per file). The file must contain a column named exactly **`review`**. Any other columns, such as an ID, a date, or a movie title, are allowed and are kept in the result. The extension check is not case sensitive, so `DATA.CSV` and `report.XLSX` work too.
* **Validation.** As soon as the file is read, the app checks that the `review` column exists. If it does not, the app shows an error that names the missing column and does not offer the analysis. This protects you from running a long job on the wrong file.
* **Empty rows.** Rows whose review is empty, missing, or made only of spaces are removed before the analysis, because there is no text to judge. If no row is left after this step, the app shows a warning and stops. A side effect to keep in mind: the result can have fewer rows than the uploaded file.
* **One click for everything.** The **Analyze Entire Dataset** button sends every remaining review through the model in one call. Numbers in the `review` column, for example, are converted to text first, so the run does not stop on them. A spinner with the message "⏳ Analyzing entire dataset... Please do not close this page." is shown while the model works.
* **Result.** Two columns are added to your table. `Sentiment` holds `Positive` or `Negative`, and `Confidence` holds the model's confidence as a number between 0.5 and 1.0.
* **Preview.** The page shows the first 5 rows of the processed table, with the confidence formatted as a percentage, so you can check the result before you download it. Long reviews are cut off inside their cell because of the table's width, and the table has a horizontal scroll bar, which is how Streamlit shows wide tables.
* **Download.** The **⬇️ Download Processed CSV** button saves the whole table as `sentiment_analysis_results.csv`, without the row numbers. In the file, the confidence is a plain number between 0 and 1 (for example `0.914`), which is easier to use in other tools than a percentage text.
* **The result survives other clicks.** The processed table is stored in the session, so clicking the download button or a chart does not remove it. Uploading a different file, or removing the file, clears the old result so that you never see the result of one file next to another file.

### 📈 Sentiment Analytics Dashboard

Under the preview, the app draws two Plotly charts side by side. Both charts use the whole result and not only the 5 preview rows.

* **Proportion of Sentiments.** A donut chart in which positive reviews are green and negative reviews are red. It answers the first question that most people have about a set of reviews: is the overall mood positive or negative, and by how much? In the sample file, for example, 11 of the 20 reviews (55%) are positive and 9 (45%) are negative.
* **AI Confidence Distribution.** A histogram of the confidence values, with the confidence on the horizontal axis and the number of reviews on the vertical axis. Plotly chooses the bin edges automatically, with up to 20 bins. A tall bar near 1.0 means that the model is very sure about many reviews. Bars near 0.5 are reviews that the model found hard, and these are the ones that deserve a human look. In the sample file, all confidences lie between about 0.70 and 0.94.
* **Interactive.** You can hover over a slice or a bar to see exact numbers, and use the toolbar of each chart to zoom, pan, or save the chart as an image.

### 🧠 The Model in Short

The model is a Bidirectional LSTM network that works on sequences of word numbers. The first layer turns each word number into a 100-number GloVe vector. Two stacked bidirectional LSTM layers read the sequence of vectors, and a final layer with a single neuron and a sigmoid function produces one number between 0 and 1.

* **The output number.** It can be read as "how likely is it that this review is positive?". A value close to 1 means very positive, a value close to 0 means very negative, and a value close to 0.5 means that the model cannot decide.
* **The label.** The app calls a review **Positive** when the number is **0.5 or higher** and **Negative** otherwise.
* **The confidence.** For a Positive review, the confidence is the output number itself. For a Negative review, it is `1 − number`. For example, a review with the output 0.171 is Negative with a confidence of 82.9%, and a review with the output 0.914 is Positive with a confidence of 91.4%. The confidence is therefore always between 0.5 and 1.0, and it describes how strongly the model leans toward the label that it chose.
* **More detail.** The section "Model Card" lists every setting, and the section "Inside the Model" walks through the layers.

### 🧹 Text Preprocessing

A raw review is messy. IMDB reviews contain HTML tags such as `<br />`, web links, punctuation, numbers, emojis, stretched words ("soooo"), and a lot of very common words. Before a review reaches the model, the function `clean_text()` in `function.py` applies the same cleaning steps that were applied during training. This is important: a model must see text in the same form at prediction time as it saw during training.

| Step | What it does | Example (before → after) |
| :--- | :--- | :--- |
| 1. Remove links | Deletes anything that starts with `http` or `www.` | `visit http://example.com now` → `visit now` |
| 2. Remove HTML tags | Replaces tags such as `<br />` with a space, so two words are not glued together | `great<br /><br />film` → `great film` |
| 3. Keep letters only | Removes digits, punctuation, and emojis | `10/10!!! would watch again :)` → `would watch again` |
| 4. Shorten stretched words | Reduces three or more repeated letters to two | `soooo gooood` → `soo good` |
| 5. Lowercase | Makes the text lowercase | `AMAZING Movie` → `amazing movie` |
| 6. Collapse spaces | Replaces runs of spaces by a single space | `a   b` → `a b` |
| 7. Remove stopwords | Removes very common English words (NLTK's list) such as "the", "is", "and", "not", and "but" | `the movie was a mess` → `movie mess` |
| 8. Lemmatize | Reduces each word to its base form with WordNet. Every word is treated as a noun, so plurals become singular | `movies characters` → `movie character` |

A complete example, run through the real function:

| | Text |
| :--- | :--- |
| **Raw review** | `<br /><br />I LOVED this movie!!! Sooooo good... Watch it at http://www.imdb.com/title 10/10 :)` |
| **After cleaning** | `loved movie soo good watch` |

Another example shows what the stopword step does to a longer sentence: `The actors were running around, and the movies were not very funny.` becomes `actor running around movie funny`. Notice that the plural words became singular, that the verb form "running" stayed unchanged because the lemmatizer works on nouns, and that the words "not" and "very" were removed. This last point has consequences, which are explained in the section "System Limitations".

### 🔢 From Words to Numbers

After cleaning, the text is still made of words, and a neural network works with numbers. Two more steps follow.

1. **Tokenizer.** A Keras `Tokenizer` that was fitted on the training reviews maps each word to an integer. The vocabulary keeps the **5,000 most frequent words**, and every other word becomes the special token `<OOV>` (out of vocabulary), which has the number 1. The most frequent words get the smallest numbers: `movie` is 2, `film` is 3, `one` is 4, `like` is 5, `time` is 6, and `good` is 7. In the example above, `loved movie soo good watch` becomes the sequence `[321, 2, 3612, 7, 32]`. Note that `soo`, with the number 3612, is rarer than the others but still inside the vocabulary.
2. **Padding.** The network needs every input to have the same length, which is **200**. A shorter sequence receives zeros at the **start** (`padding="pre"`), so the real words sit at the end, right before the LSTM's final output. A longer sequence is cut at the **end** (`truncating="post"`), so the **first 200 words** are kept. The 5-word example above receives 195 zeros in front of it, and a review with 300 words after cleaning is cut to its first 200 words.

### ⚡ Performance and Reliability

* **Loaded once.** The model, the tokenizer, and the NLTK word lists are loaded one time per server process with `st.cache_resource`, and not on every click. The first start of the app is therefore slower than the later interactions.
* **NLTK data.** The first start downloads the two NLTK resources that are missing (`stopwords` and `wordnet`). This needs an internet connection once, and the files are reused afterward.
* **Session state.** The batch result lives in `st.session_state.result`, so it stays on the screen while the user clicks other widgets. Each browser tab has its own session, so the results of different visitors never mix.
* **Specific error handling.** The single analysis, the batch analysis, and the chart drawing each have their own `try` and `except` blocks with specific messages, which makes problems easier to understand and to report.

---

## 🧬 Model Card

| Item | Value |
| :--- | :--- |
| **Task** | Binary sentiment classification (Positive or Negative) of English movie reviews |
| **Training data** | The "IMDB Dataset of 50K Movie Reviews" (25,000 positive and 25,000 negative reviews) plus **830 synthetic reviews** that were written to be tricky (sarcasm, praise that turns into criticism, and backhanded compliments). Of these, 430 are labeled positive and 400 negative, and 799 of the 830 are unique. In total, 50,830 reviews |
| **Split** | 80% training and 20% testing with a fixed random seed of 42, which gives 40,664 training reviews and 10,166 test reviews |
| **Cleaning** | The pipeline in the section "Text Preprocessing" |
| **Tokenizer** | Keras `Tokenizer` with `num_words=5000` and an out-of-vocabulary token `<OOV>`, fitted on the training part only so that no information from the test part leaks into it. It saw 81,370 distinct words, and the model uses the 5,000 most frequent ones |
| **Sequence length** | 200 (padding at the start, and cutting at the end) |
| **Embedding** | GloVe 6B, 100 dimensions (400,000 vectors). 4,998 of the vocabulary words were found in GloVe, and 1 was not and keeps a zero vector. The embedding layer is trainable, so the vectors were fine-tuned during training |
| **Network** | Embedding → SpatialDropout1D (0.3) → Bidirectional LSTM (32 units, dropout 0.5, recurrent dropout 0.3, returns the full sequence) → Bidirectional LSTM (16 units, dropout 0.5, recurrent dropout 0.2) → Dense (1 unit, sigmoid, L2 regularization 0.01) |
| **Parameters** | 544,449 in total (500,000 of them in the embedding layer) |
| **Training** | Adam optimizer, binary cross-entropy loss, up to 25 epochs, batch size 64, 20% of the training data held out for validation, and early stopping on the validation loss with a patience of 3 epochs |
| **Training run** | Training stopped after 14 epochs, and the weights of the best epoch (epoch 11, validation loss 0.3118, validation accuracy 87.83%) were restored |
| **Reported test result** | **88.18% accuracy** and a test loss of 0.3114 on the 10,166 test reviews |
| **Hard sentences** | On 8 hand-written tricky sentences, the training notebook reported 6 correct predictions. The two mistakes were sentences that start negative and end positive |
| **Saved files** | `models/model_sentiment_lstm.h5` (the network, saved with Keras 3.10.0) and `models/IMDB_Sentiment_Tokenizer.joblib` (the tokenizer) |

> ℹ️ The training numbers in this table come from the training notebook, which is not published yet (see "coming soon" above). The layer settings and the parameter count in the table were also checked directly in the saved model file. In addition, the scores that the saved model gives to the 8 hand-written sentences match the scores printed in the notebook exactly (to six decimal places), which confirms that `models/model_sentiment_lstm.h5` is the model that was trained in the notebook.

> 🔎 **Independent sanity check.** As an extra check, the saved model was run on the 2,000 reviews of NLTK's `movie_reviews` corpus, which is a different collection of IMDB reviews. It reached **81.70% accuracy** there. Those reviews are longer and come from another collection, so this number is lower than the notebook's result. Read it as a sanity check, not as a benchmark.

### 🔬 Inside the Model

| # | Layer | Output shape | Parameters | What it does |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Embedding` (5,000 words × 100 numbers, starts from GloVe) | 200 × 100 | 500,000 | Replaces each of the 200 word numbers by its 100-number vector. Words with a similar meaning have similar vectors |
| 2 | `SpatialDropout1D` (0.3) | 200 × 100 | 0 | During training only, switches off whole embedding dimensions at random, which makes the model less likely to memorize the training data |
| 3 | `Bidirectional` `LSTM` (32 units) | 200 × 64 | 34,048 | Reads the 200 vectors from left to right and from right to left, and returns a 64-number summary for every position (32 from each direction) |
| 4 | `Bidirectional` `LSTM` (16 units) | 32 | 10,368 | Reads the sequence of summaries again and returns one 32-number summary of the whole review |
| 5 | `Dense` (1 unit, sigmoid, L2 0.01) | 1 | 33 | Turns the 32 numbers into one number between 0 and 1. The L2 term keeps the weights small |
| | **Total** | | **544,449** | |

The dropout and recurrent dropout settings in the LSTM layers also work only during training. They randomly ignore a part of the connections so that the network cannot rely on a few of them, and they reduce overfitting. At prediction time, all connections are used, so the same input always gives the same result.

### 📉 Training History

The table shows each epoch of the training run in the notebook. *Training* values are measured on the 80% of the training data that the model learns from, and *validation* values are measured on the 20% that it does not learn from.

| Epoch | Training accuracy | Training loss | Validation accuracy | Validation loss |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 57.30% | 0.6825 | 79.97% | 0.4738 |
| 2 | 76.76% | 0.5079 | 84.15% | 0.3975 |
| 3 | 81.89% | 0.4304 | 85.22% | 0.3771 |
| 4 | 83.32% | 0.4030 | 86.44% | 0.3361 |
| 5 | 84.47% | 0.3775 | 86.73% | 0.3336 |
| 6 | 84.68% | 0.3734 | 87.26% | 0.3303 |
| 7 | 86.60% | 0.3386 | 87.48% | 0.3214 |
| 8 | 86.99% | 0.3295 | 87.58% | 0.3187 |
| 9 | 87.73% | 0.3166 | 87.10% | 0.3265 |
| 10 | 87.95% | 0.3088 | 87.68% | 0.3161 |
| **11** | 89.00% | 0.2944 | **87.83%** | **0.3118** |
| 12 | 88.91% | 0.2932 | 87.72% | 0.3158 |
| 13 | 89.11% | 0.2830 | 87.30% | 0.3226 |
| 14 | 89.07% | 0.2865 | 87.97% | 0.3205 |

The validation loss reached its lowest value at epoch 11 and did not improve in the next three epochs, so early stopping ended the training after epoch 14 and restored the weights of epoch 11. The training accuracy is a little higher than the validation accuracy in the last epochs, which is normal, and the gap is small, so the model is not strongly overfitted. The final result on the separate test set (88.18%) is close to the validation accuracy.

### 🧪 The 8 Hard Sentences

The notebook ends with 8 hand-written sentences that are designed to confuse sentiment models. The table shows the pattern of each sentence, the expected label, and what the saved model returns. The score is the model's output number, where 0.5 or higher means Positive.

| # | Pattern | Expected | Score | Prediction | Correct? |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | Contrast: a pessimistic start and a positive end | Positive | 0.689 | Positive | ✅ |
| 2 | Conditional praise: an exception to a bad habit | Positive | 0.299 | Negative | ❌ |
| 3 | Polite criticism: praises one thing, destroys the main one | Negative | 0.197 | Negative | ✅ |
| 4 | Double negation: convoluted wording | Positive | 0.842 | Positive | ✅ |
| 5 | Shattered high expectations | Negative | 0.148 | Negative | ✅ |
| 6 | Subtle sarcasm without negative words | Negative | 0.263 | Negative | ✅ |
| 7 | Technical praise, narrative condemnation | Negative | 0.152 | Negative | ✅ |
| 8 | A skeptical opening, redeemed by the ending | Positive | 0.412 | Negative | ❌ |

The model gets 6 of the 8 right. Both mistakes are sentences that start with doubt or dislike and end with praise, and the model leans toward the negative opening. Sentence 8 (score 0.412) is close to the 0.5 line, so the model is not far from the right answer.

---

## 🎯 Context & Problem Statement

Reading and judging reviews by hand does not scale. A film studio, a streaming platform, a student, or a movie fan may face hundreds or thousands of free-text opinions and want to know the overall mood. Each point below describes a friction point that this app is designed around.

### 📉 The Problems

1. **Opinions are hidden in free text.** A star rating is easy to count, but the written part of a review says much more, for example what the viewer liked or disliked. Nobody can read thousands of reviews to find the overall mood.
2. **Reading takes time and is subjective.** Two people can judge the same review differently, and a tired reader makes mistakes. When the number of reviews grows, a manual summary becomes slow and inconsistent.
3. **Trained models are hard to use for non-programmers.** A neural network in a notebook cannot be tried by a manager, a teacher, or a classmate. The distance between "a model exists" and "someone can use it" is large.
4. **Results need a usable form.** A list of numbers is not enough. People want a clear label, a score that says how sure the model is, a chart for a report, and a file that they can open in their usual tools.
5. **Review text is messy.** It contains HTML tags, web links, punctuation, stretched words, and many words that carry no opinion. A model that is fed this noise performs worse.

### 💡 The Solution

1. 🤖 **Addressing the volume.** The model labels a review in a fraction of a second, and the batch mode labels a whole file with a single click, so the work that took hours takes seconds.
2. ⚖️ **Addressing the subjectivity.** The same model and the same rules are applied to every review, so the results are consistent and repeatable. The same text always gets the same score.
3. 🖥️ **Addressing the access.** A web page with a text box and an upload button needs no code and no installation from the user.
4. 📦 **Addressing the form of the results.** The app gives a label, a confidence score, a donut chart, a histogram, and a CSV download, which cover what most people need for a summary or a report.
5. 🧹 **Addressing the messy text.** A cleaning pipeline removes noise and normalizes the words before every prediction, in the same way as during training.

### 🧩 Problem, Solution, and Where It Lives in the Code

| Problem | How the app addresses it | Where to find it |
| :--- | :--- | :--- |
| Too many reviews to read | Batch analysis of a whole file | Section 4 of `app.py` |
| Inconsistent judgments | One model and one pipeline for every review | `analyze_with_lstm` in `function.py` |
| Models are hard to use | A Streamlit page with two tabs | Sections 1 to 4 of `app.py` |
| Results are hard to use | Label, confidence, charts, and CSV download | Sections 3 and 4 of `app.py` |
| Messy text | The cleaning pipeline | `clean_text` in `function.py` |

---

## 🛠️ Tech Stack

* **Web app: Streamlit.** It builds the page, the tabs, the text box, the uploader, and the buttons from Python alone, and it keeps the session state for each visitor.
* **Deep learning: TensorFlow 2.16.2 with Keras 3.10.0.** They load the saved LSTM model and run it. Keras 3.10.0 is the version that saved the model file, so loading the file is safe.
* **Text processing: NLTK and `re`.** NLTK provides the English stopword list and the WordNet lemmatizer, and Python's `re` module applies the cleaning rules.
* **Data handling: Pandas and `openpyxl`.** Pandas reads and writes tables, and `openpyxl` lets it read Excel files.
* **Charts: Plotly Express.** It draws the donut chart and the histogram with hover information and a toolbar.
* **Model files: `joblib` and HDF5.** `joblib` loads the saved tokenizer, and the network is stored in the HDF5 (`.h5`) format.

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
    H -- "Yes" --> H2["Remove empty reviews"]
    H2 --> H3{"Any review left?"}
    H3 -- "No" --> H4["Show warning: no valid reviews"]
    H3 -- "Yes" --> J["User clicks Analyze Entire Dataset"]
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
* **Text area.** "📝 Enter your movie review here:" with the placeholder "Type a review in English (e.g., 'The cinematography was absolutely fantastic!')" and a help tooltip.
* **Button.** The full-width **Analyze Text** button.
* **Result area.** The heading "📊 Analysis Result", the repeated input text, and the green or red sentiment box with the confidence score.
* **Guidance.** The blue "Quick Start Guide" while nothing has been typed or clicked, or a yellow warning when the button is clicked with an empty text area.

**Tab 2: 📊 Batch Processing (CSV/Excel)**
* **Uploader.** "📂 Upload your dataset (CSV or Excel)" with a help tooltip that names the required `review` column.
* **Button.** The full-width **Analyze Entire Dataset** button, which appears after a valid file has been uploaded.
* **Result.** "📊 Batch Analysis Result" with the sentence "Previewing the first 5 rows of your processed dataset:", the preview table, and the **⬇️ Download Processed CSV** button.
* **Dashboard.** "📈 Sentiment Analytics Dashboard" with the donut chart "Proportion of Sentiments" on the left and the histogram "AI Confidence Distribution" on the right.

### 🔁 Session Behavior Worth Knowing

* Only the **batch result** is kept in session state (as `st.session_state.result`). The result of a single review is shown right after the click and is not stored.
* Uploading a new file, or removing the file, **clears** the old batch result through the `clear_status` callback of the uploader.
* Refreshing the page clears everything, including the uploaded file.
* Each browser tab has its own session, so the results of different visitors do not mix.

### 🧮 What Each Action Does

| Action | Single result | Batch result | Uploaded file |
| :--- | :--- | :--- | :--- |
| Click **Analyze Text** | Shown | Kept | Kept |
| Click **Analyze Entire Dataset** | Not affected | Created and shown | Kept |
| Click **Download Processed CSV** | Not affected | Kept (the page reruns, and the result survives in session state) | Kept |
| Upload a different file | Not affected | Cleared | Replaced |
| Remove the file with the ✕ | Not affected | Cleared | Removed |
| Switch between the two tabs | Stays on the screen, because switching tabs does not rerun the app | Kept | Kept |
| Refresh the page | Lost | Lost | Lost |

---

## 📦 Installation & Usage

### 📋 Prerequisites

* **Python 3.9 to 3.12.** The app was checked with Python 3.12. TensorFlow 2.16.2 does not support Python 3.13, so use 3.12 or an earlier version.
* **pip**, which comes with Python.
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
2.  Type or paste a movie review in English. A few sentences work best.
3.  Click **Analyze Text**.
4.  Read the sentiment and the confidence score in the green or red box. A confidence close to 50% means that the model is unsure, and a confidence close to 100% means that it is very sure.

**Analyze a file**
1.  Prepare a `.csv` or `.xlsx` file with a column named `review`. You can start with `sample_data/sample_reviews.csv`.
2.  Open the **📊 Batch Processing (CSV/Excel)** tab and upload the file.
3.  Click **Analyze Entire Dataset**.
4.  Read the preview, the donut chart, and the histogram.
5.  Click **⬇️ Download Processed CSV** to save the full table, and open it in your favorite spreadsheet tool.

### 💬 Example Reviews to Try

These examples show what the model does well and where it struggles. The scores are the confidence that the app shows.

| Review | Expected result |
| :--- | :--- |
| *An absolute masterpiece. The acting was superb and the story kept me hooked from start to finish.* | Positive, about 91% |
| *This movie was a complete waste of time. The story made no sense and the acting was wooden.* | Negative, about 83% |
| *Terrible script, boring characters, and a painfully slow pace. I almost fell asleep.* | Negative, about 89% |
| *Great cinematography, but the story felt empty and the characters were forgettable.* | Negative, about 89% (mixed opinion, decided by the stronger complaint) |
| *This movie is not good.* | Positive, only about 52%. The word "not" is removed in the cleaning step, so the cleaned text is the same as for "This movie is good". See the limitations |

---

## 🧪 Sample Data and Its Results

The file `sample_data/sample_reviews.csv` has one column, `review`, and 20 rows. The first 7 rows are clearly positive, the next 7 are clearly negative, and the last 6 have mixed opinions, which are harder for the model. The table shows what the app returns for every row.

| # | Review | Sentiment | Confidence |
| :---: | :--- | :---: | :---: |
| 1 | An absolute masterpiece. The acting was superb and the story kept me hooked from start to finish. | Positive | 91.40% |
| 2 | I loved every minute of this movie. The soundtrack alone is worth the ticket price. | Positive | 86.73% |
| 3 | One of the best films I have seen this year. Heartwarming, funny, and beautifully shot. | Positive | 93.45% |
| 4 | The plot was clever and the performances were outstanding. Highly recommended! | Positive | 91.26% |
| 5 | A delightful surprise. Great characters, sharp dialogue, and a satisfying ending. | Positive | 93.82% |
| 6 | Brilliant direction and a fantastic cast. I would happily watch it again. | Positive | 89.56% |
| 7 | Stunning visuals and an emotional story that stayed with me for days. | Positive | 88.43% |
| 8 | This movie was a complete waste of time. The story made no sense and the acting was wooden. | Negative | 82.86% |
| 9 | Terrible script, boring characters, and a painfully slow pace. I almost fell asleep. | Negative | 89.13% |
| 10 | I really wanted to like it, but the ending was so disappointing that it ruined everything. | Negative | 72.82% |
| 11 | The worst film I have watched in years. Awful dialogue and zero chemistry between the leads. | Negative | 80.04% |
| 12 | Overhyped and dull. The special effects looked cheap and the jokes were not funny at all. | Negative | 78.02% |
| 13 | A confusing mess from beginning to end. I regret paying for this. | Negative | 71.06% |
| 14 | Poorly edited, badly acted, and way too long. Avoid this one. | Negative | 78.12% |
| 15 | The first half was slow, but the second half turned out to be surprisingly good. | Positive | 78.73% |
| 16 | Great cinematography, but the story felt empty and the characters were forgettable. | Negative | 88.74% |
| 17 | It was not bad, not great either. Just an average movie for a lazy afternoon. | Negative | 76.15% |
| 18 | The lead actor was excellent, yet the script let him down in several scenes. | Positive | 70.59% |
| 19 | I expected much more, although a few scenes were genuinely entertaining. | Positive | 85.99% |
| 20 | Not the masterpiece people say it is, but still worth watching once. | Positive | 76.64% |

**How to read this table.**
* All 14 clearly positive or clearly negative reviews (rows 1 to 14) get the label that a person would expect. Their confidences range from about 71% to 94%.
* The 6 mixed reviews (rows 15 to 20) have no single right answer. A reader could call row 17 "neutral", and rows 18 to 20 are balanced between praise and disappointment. The model has to choose one of its two labels, and its confidence is mostly lower than for the clear reviews.
* Together, the 20 rows give 11 Positive and 9 Negative reviews, which is the 55% and 45% that the donut chart in the gallery shows. The lowest confidence is 70.59% (row 18) and the highest is 93.82% (row 5), which is the range that the histogram shows.

---

## 📏 Data Rules

* **Required column.** The file must have a column named exactly **`review`** (in lowercase). The app looks for this name and shows an error if it is missing, so check the header row of your file. The other columns are kept and appear in the downloaded file.
* **File types.** `.csv` and `.xlsx` are accepted. For Excel files, only the **first sheet** is read, so move your data to the first sheet if it is somewhere else.
* **Language.** English only. The cleaning step removes every character that is not an English letter, and the vocabulary is English. Words in other languages are mostly removed or unknown to the model, so the result is not reliable.
* **Text in the `review` column.** Numbers are converted to text. Rows whose review is empty or contains only spaces are removed before the analysis, so they do not appear in the results or in the downloaded file, and the result can have fewer rows than the uploaded file. If you need to match the results to your original rows, keep an ID column in the file, because the row numbers in the result are counted again from 0.
* **Length.** Only the first **200** words of a review (after cleaning) are used. A review that is longer than that is judged by its beginning.
* **Size.** The whole file is read into memory and analyzed in one call. Very large files can run out of memory on a small server. If this happens, split the file into several smaller ones.
* **Sample file.** `sample_data/sample_reviews.csv` shows the expected format and gives you something to try right away.

---

## 💡 Best Practices & FAQ

### ✍️ Tips for Better Results
* **Write complete sentences.** The model works best on reviews of one or more sentences that describe an opinion, like the reviews in the training data. A single word gives the model very little to work with.
* **Keep to movies.** The model learned from movie reviews, so words that are typical for movies (acting, plot, cinematography) are well understood. For products or restaurants, the results are less reliable.
* **Prefer explicit opinions.** "The plot was boring and the acting was wooden" is easy. Subtle sarcasm and reviews that need knowledge of the film are hard.
* **Be careful with negations.** Words like "not" and "no" are removed in the cleaning step, so a short sentence that depends on them can be misjudged (see the limitations). Longer reviews with several clear opinion words are more robust.
* **Look at the confidence.** Values close to 50% are close calls. When you analyze a file, sort the downloaded result by confidence and check the lowest ones by hand.
* **Keep an ID column.** In the batch mode, rows with empty reviews are dropped, so an ID column helps to match the results to your own data.

### ❓ Frequently Asked Questions

* **What does the confidence score mean?**
    It is how strongly the model leans toward the label that it chose, between 50% and 100%. For a Positive review it is the model's output number, and for a Negative review it is one minus that number. It is **not** a guarantee that the label is right, and it is not a calibrated probability of being correct. A value close to 50% means that the model is unsure.

* **Why is a mixed review labeled so firmly?**
    The model has only two outputs and no "Neutral" or "Mixed" option. A review with both praise and criticism still gets a Positive or a Negative label, and the model can be fairly sure about it even when a person would call it mixed. In the sample file, row 17 ("not bad, not great either") is labeled Negative with 76% confidence.

* **Why does "This movie is not good" come out as Positive?**
    The cleaning step removes common words with NLTK's stopword list, and that list contains "not", "no", "nor", "but", and "very". After cleaning, "This movie is good" and "This movie is not good" both become "movie good", so the model sees exactly the same input and gives the same score of 0.516 (Positive, with only 51.6% confidence). This is a known limitation of the pipeline, which was also used during training.

* **Which reviews are hard for the model?**
    Sarcasm, reviews that start negative and end positive (or the other way around), reviews that depend on negations, and long, balanced reviews. These are also the kinds of sentences that the model got wrong in its own tests.

* **Does it work in other languages?**
    No. The model, the stopword list, and the lemmatizer are for English, and the cleaning step removes characters that are not English letters.

* **Why is the first start slow?**
    TensorFlow has to be imported, the model and the tokenizer are loaded from disk, and NLTK may download two word lists. After that, the loaded objects are cached, and later predictions are fast.

* **Why is the confidence in the downloaded file a number like 0.93 and not 93%?**
    The preview formats the number as a percentage for easy reading. The CSV keeps the plain number between 0 and 1, which is easier to sort, filter, and calculate with in other tools.

* **Why does the result have fewer rows than my file?**
    Rows whose `review` cell is empty or contains only spaces are removed before the analysis, because there is no text to judge. Use an ID column to match the result to your original rows.

* **Can I analyze the same file again?**
    Yes. Click **Analyze Entire Dataset** again. Uploading a different file clears the old result.

* **Is my text sent to an outside service?**
    No. The prediction runs inside the app, and no external AI service is used. The text only goes to the server that runs the app. The only internet access that the code needs is the one-time NLTK download of two word lists.

* **Can I use the model for important decisions?**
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
* **The Analyze Entire Dataset button does not appear.** The uploaded file has no `review` column, every review in it is empty, or no file is uploaded. Read the message under the uploader to see which case applies.
* **The result has fewer rows than my file.** Rows with an empty `review` (an empty cell or only spaces) are removed before the analysis, because there is no text to judge. Compare the number of rows to find them. If every row is empty, the app shows the warning "No valid reviews found in the 'review' column after removing empty rows" and does not offer the analysis button.
* **My Excel data is not found.** Only the first sheet of an Excel file is read. Move the data to the first sheet.
* **The table disappeared after I uploaded another file.** This is intended. A new upload clears the old result so that two files are never mixed.
* **The results look wrong for my text.** Check that the text is in English and about movies, and look at the confidence. Values close to 50% mean that the model is unsure. Also check whether the text depends on negations such as "not".
* **The app is slow on the first click.** The first prediction may be slower, because TensorFlow prepares itself. Later predictions are fast.
* **The app does not start on my computer.** Check that you use Python 3.12 or an earlier version (3.9 to 3.12), that you installed the pinned versions from `requirements.txt` in a clean virtual environment, and that you start the app from the project folder.

---

## 🔐 Privacy at a Glance

| Item | Leaves the app? | Where it lives |
| :--- | :--- | :--- |
| The review text you type | No. It is processed inside the app | In memory during the prediction |
| The file you upload | No. It is read in memory and analyzed by the local model | In the session of your browser tab |
| The results | No | In the session of your browser tab. The download is a file that you save |
| The NLTK word lists | They are downloaded once from the NLTK data server | On the server that runs the app |

The app has no login, no database, and no external AI service, and it does not write your data to disk. Even so, if you use the hosted demo, your text is processed on the server that runs the app, so do not enter anything that you consider private. For sensitive data, run the app on your own computer.

---

## 🧱 Code Walkthrough

### 📄 `app.py`, Section by Section

| Section | Name in the code | What it does |
| :--- | :--- | :--- |
| 0 | Required libraries & dependencies | Imports Pandas, Plotly Express, Streamlit, and the helpers from `function.py` |
| 1 | Page configuration & session state | Sets the title, the icon, and the centered layout, draws the heading and the introduction, and prepares the session state |
| 2 | Main layout: tabs for different input methods | Creates the two tabs |
| 3 | Tab 1: single text input analysis | Draws the text box and the button, runs the prediction, shows the colored result, and handles errors |
| 4 | Tab 2: batch processing | Handles the upload and the validation, removes empty rows, runs the batch prediction, stores the result, and draws the preview, the download button, and the two charts |

### 🧰 `function.py`, Part by Part

| Part | What it does |
| :--- | :--- |
| `MAX_LENGTH = 200` | The sequence length. It must match the one used in training |
| `load_all_model()` | Cached with `st.cache_resource(show_spinner=False)`. Downloads missing NLTK data, then loads the tokenizer and the model |
| Global objects | `tokenizer`, `model_lstm`, the stopword set, and the lemmatizer, created once |
| `clean_text(text)` | The cleaning pipeline described in the section "Text Preprocessing" |
| `analyze_with_lstm(target)` | Cleans a list of texts, turns them into padded sequences, and returns the model's probabilities |
| `init_state()` | Creates `st.session_state.result` as `None` |
| `clear_status()` | Sets `result` back to `None`. It is called when the uploaded file changes |

### 🧠 A Note on Loading

The cached loading function is called when `function.py` is imported. Streamlit treats a visible loading message as a Streamlit command, and `st.set_page_config` must be the first Streamlit command of a run. For this reason, the loading function is declared with `show_spinner=False`, so that the first start of the app does not fail.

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
*A negative review, "This movie was a complete waste of time. The story made no sense and the acting was wooden", was typed and analyzed. The app shows a **red box** with **Sentiment: Negative** and **Confidence Score: 82.86%**. For a Negative review, the confidence is one minus the model's output number, which was 0.171 here.*

### 4. 📂 Batch Mode: Upload
![Batch Upload](assets/batch_upload.png)
*The second tab, **📊 Batch Processing (CSV/Excel)**. The uploader accepts `CSV` and `XLSX` files with a limit of 200 MB per file. The included `sample_reviews.csv` (1.6 KB) was uploaded, and the full-width **Analyze Entire Dataset** button has appeared. The click on this button starts the analysis of every row.*

### 5. 📋 Batch Mode: Result and Download
![Batch Result](assets/batch_result.png)
*After the analysis, "📊 Batch Analysis Result" previews the first 5 rows of the processed table. The table has the original `review` column and the two new columns, `Sentiment` and `Confidence`. In this preview, all five reviews are Positive, with confidences of 91.40%, 86.73%, 93.45%, 91.26%, and 93.82%. The first row is the same review as in the single-review example, and it gets the same score. Long reviews are cut off inside their cell because of the width of the table, and the table has a horizontal scroll bar, which is how Streamlit shows wide tables. Under the table, the **⬇️ Download Processed CSV** button saves the whole table.*

### 6. 📈 Batch Mode: Dashboard
![Batch Dashboard](assets/batch_dashboard.png)
*The "📈 Sentiment Analytics Dashboard" for the 20 sample reviews. The donut chart, "Proportion of Sentiments", shows **55% Positive (green)** and **45% Negative (red)**, which is 11 and 9 reviews. The histogram, "AI Confidence Distribution", shows how many reviews fall into each confidence range. In this sample, the confidences lie between about 0.70 and 0.94, and the tallest bar (4 reviews) is near 0.90.*

---

## ⚠️ System Limitations

### 🏗️ Architectural Limitations
* **English only.** The cleaning rules remove every character that is not an English letter, and the vocabulary is English. A review in another language is reduced to a few meaningless fragments, and the result is not reliable.
* **Two classes only.** There is no Neutral class. Every review is forced into Positive or Negative, so mixed and neutral reviews get a label that may not describe them well.
* **Vocabulary of 5,000 words.** Less common words become the "unknown" token `<OOV>`, so the model cannot use them. A review with many rare words, such as names, jargon, or slang, carries less information than it seems.
* **Only the first 200 words count.** A long review is cut at the end, so an opinion at the end of a long review can be missed.
* **Whole file in memory.** A large upload is read and analyzed in one call, which can exhaust the memory of a small server.
* **Only the first Excel sheet is read.** Other sheets are ignored.
* **Empty reviews are dropped, not labeled.** Rows with an empty review are removed from the result, so the output can have fewer rows than the input, and the original row positions are not kept.
* **Preview shows five rows.** The dashboard uses the whole result, but the table on the page shows only the first 5 rows. Use the download for all rows.
* **No stored history.** Results are lost when the page is refreshed, and nothing is saved on the server.
* **Heavy dependencies.** TensorFlow makes the first start slow and needs a lot of disk space and memory.
* **Pinned versions.** The app depends on specific versions of TensorFlow and Keras to load the saved model file. The `.h5` file is a legacy Keras format.
* **NLTK download at the start.** The first start needs internet access to get two word lists.

### 🔬 Model Limitations
* **Not perfect.** The reported accuracy is about 88% on the notebook's own test data, so roughly one review in eight can be labeled wrongly. On another collection of IMDB reviews, a sanity check gave about 82%.
* **Negations are lost.** The stopword list that is used in the cleaning step contains negation words such as "not", "no", and "nor", and other words that carry meaning in a sentence such as "but" and "very". They are removed before the model sees the text. As a result, "This movie is good" and "This movie is not good" look identical to the model and get the same score. The pipeline is the same as in training, so the model learned from text without these words, and a short review that depends on a negation is easy to misjudge. Longer reviews with several clear opinion words are more robust.
* **Sarcasm and reversals.** The model can be fooled by praise that turns into criticism, sarcasm, and sentences that start negative and end positive. Both mistakes in the 8 hard sentences are of the second kind, and the removal of words such as "but" in the cleaning step may contribute to this.
* **Domain.** The model was trained on movie reviews. Text about other topics, such as products or services, can be misjudged.
* **Training data effects.** The training data contains 830 synthetic reviews that follow similar patterns. They are only about 1.6% of the data, but they are written in a repeated style, and a random split puts similar sentences in both the training and the test part, so the reported accuracy may be a little optimistic.
* **Confidence is not accuracy.** A high confidence does not guarantee a correct label, and a confidence close to 50% means only that the model could not decide.
* **Lemmatizer behavior.** The lemmatizer treats every word as a noun, so it changes plurals ("movies" to "movie") but does not turn verb forms such as "running" into "run".

---

## 🔮 Future Work
* **Publish the training notebook** in its own repository and link it from this README (coming soon).
* **Keep negations.** Remove the negation words ("not", "no", "nor", and similar words) from the stopword list, or add a rule that joins them with the next word, and train the model again. This would help short reviews that depend on a negation.
* **A Neutral class** or a "mixed" label for reviews with both praise and criticism, instead of forcing every review into two classes.
* **Keep empty rows** in the output with a "No text" label, so that the row count stays the same.
* **Show all rows** of the result with paging, and let the user choose the preview size.
* **Choose the Excel sheet** and the name of the text column in the interface, instead of requiring the name `review`.
* **Explain the prediction** by highlighting the words that pushed the score up or down.
* **Support more languages** with a multilingual model.
* **Use the native Keras format** (`.keras`) instead of the legacy `.h5` format.
* **Model comparison** with other architectures on the same data, shown side by side in the app.

---

## ☁️ Deployment Notes

The live demo runs on **Streamlit Community Cloud**. To deploy your own copy:
1. Put the whole project folder, including `models/`, in a GitHub repository.
2. Create a new app on Streamlit Community Cloud, choose the repository and the branch, and set `app.py` as the main file.
3. Choose **Python 3.12 or an earlier supported version (3.9 to 3.12)**, because TensorFlow 2.16.2 does not support Python 3.13.
4. Deploy. The first build takes a while, because TensorFlow is large. The first start also downloads two NLTK word lists.

The model files are about 10 MB in total, so they fit in an ordinary GitHub repository without special storage. No secret and no key is needed, so there is nothing to configure in the server settings.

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
* **Truncating:** Cutting a sequence that is longer than the allowed length.
* **Stopwords:** Very common words, such as "the" and "is", that are removed because they usually carry little meaning for sentiment.
* **Lemmatization:** Reducing a word to its base form, such as "movies" to "movie".
* **Dropout:** A training technique that switches off a random part of the network so that it does not memorize the training data.
* **L2 regularization:** A small penalty on large weights that keeps the model simple.
* **Sigmoid:** A function that squeezes a number into the range between 0 and 1. It is used for the final output.
* **Threshold:** The cut-off value. Here it is 0.5: from 0.5 up is Positive.
* **Confidence:** In this app, how strongly the model leans toward the label that it chose, shown as the probability of that label.
* **Epoch:** One full pass of the training data through the network.
* **Early stopping:** Stopping training when the validation loss no longer improves.
* **Overfitting:** When a model learns the training data too well and performs worse on new data.
* **Session state:** The temporary memory that Streamlit keeps for one open browser tab.

---

## 📜 License

This project is released under the **MIT License**. See the `LICENSE` file for details.

---
**Author:** [Silvio Christian, Joe](https://www.linkedin.com/in/silvio-christian-joe)

*"Turning thousands of opinions into one clear signal."*
