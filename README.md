# 🎬 IMDB Movie Review Sentiment Analyzer: Bidirectional LSTM & Streamlit

![Python](https://img.shields.io/badge/Python-3.9%20to%203.12-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.16.2-FF6F00?logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-3.10.0-D00000?logo=keras&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-Text%20Cleaning-3776AB)
![Plotly](https://img.shields.io/badge/Plotly-Charts-3F4F75?logo=plotly&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://imdb-sentiment-lstm-app.streamlit.app/)

## 📌 Overview

This repository contains a Streamlit web application that reads an English movie review and decides whether the opinion in it is **Positive** or **Negative**, together with a confidence score that shows how strongly the model leans toward that answer. The decision is made by a **Bidirectional LSTM**, which is a type of neural network that reads a sentence word by word in both directions, so that each word is understood in the context of the words around it. You can analyze a single review by typing it into a text box, or you can upload a CSV or Excel file and have every row labeled at once, with a dashboard that summarizes the result.

This is the **lightweight, LSTM-only edition** of the analyzer. The model and its tokenizer take only about 10 MB and are stored directly in this repository, which means the app does not need to download a model from an external hub, does not call any outside AI service, and does not ask for an API key or an account. If you would like to switch between this LSTM and a fine-tuned **RoBERTa** transformer inside one application, you can use the combined version at [imdb-sentiment-lstm-roberta-streamlit](https://github.com/viochris/imdb-sentiment-lstm-roberta-streamlit).

🔗 **Try it live:** [IMDB Sentiment Analyzer on Streamlit Cloud](https://imdb-sentiment-lstm-app.streamlit.app/)

> **Note:** This is an educational and portfolio project. The model can be wrong, so its labels should not be the only basis for an important decision.

### ✨ Key Features
* 📝 **Single review analysis.** Type or paste one review, click a button, and read the sentiment and confidence score in a green box for a positive result or a red box for a negative one. This mode is meant for quick checks, for example when you want to see how the model reads one particular comment. The text that you analyzed is repeated above the result, so it is always clear which review the label belongs to.
* 📊 **Batch processing.** Upload a `.csv` or `.xlsx` file with a `review` column, and the app labels every non-empty row while keeping your other columns, such as an ID or a movie title, exactly where they are. This is useful when you have many reviews from a survey or a comment export, because you do not have to copy and paste them one by one. The two new columns, `Sentiment` and `Confidence`, sit next to your original data, so every label can be traced back to its review.
* 📈 **Analytics dashboard.** A donut chart shows the share of positive and negative reviews, and a histogram shows how confident the model is across the whole file. Together, the two charts let you understand the overall mood and the certainty of the predictions without reading the whole table. Both charts are interactive, so you can hover over them to see the exact numbers.
* ⬇️ **Downloadable results.** The processed table can be saved as a CSV file and opened in Excel, Google Sheets, or any other tool you already use. The file contains every processed row and not only the five rows shown in the preview. This makes it easy to sort, filter, or include the results in a report after you leave the app.
* 🧹 **Automatic text cleaning.** Links, HTML tags, punctuation, and other noise are removed before prediction, so you can paste raw reviews without preparing them first. The cleaning follows the same steps that were used on the training data, so the model receives text in a familiar form. It happens in the background for both the single mode and the batch mode.
* 🛡️ **Readable error messages.** Problems such as a missing column or a file without any valid review are explained on the page in plain language. Instead of only showing a technical crash, the page tells you what went wrong and, in common cases, what to do about it. This helps users who are not familiar with programming to fix their file or input and try again.

---

## 🎯 Context & Problem Statement

A star rating is easy to count, but the written part of a review is where people actually express what they thought about a movie. Reading a handful of reviews is not a problem, but the work becomes slow and tiring once there are hundreds or thousands of them, which can happen with audience surveys, comment exports, or collections of reviews gathered for research.

### 🧩 The Problem
1. **Written opinions are difficult to summarize.** Free text cannot be counted the way a rating can, so someone has to read each review before knowing whether the overall response is mostly good or mostly bad. A single review can also mix several points, such as praise for the acting and complaints about the story, which makes a quick glance unreliable. As the number of reviews grows, getting a picture of the audience response takes more and more effort.
2. **Manual labeling is slow and inconsistent.** Two readers may judge the same mixed review differently, and even one reader can apply a different standard after going through a long list. Fatigue, personal taste, and mood can all influence the decision, especially when a review is not clearly positive or negative. The result is a set of labels that is hard to compare and that takes a long time to redo if something looks wrong.
3. **A raw model is not easy to use.** A trained neural network on its own is not helpful to someone who does not write code, because that person has no simple way to give it text and read the answer. They would need to install libraries, load the model files, and prepare the text in exactly the right way before getting a single prediction. Without an interface, the model stays an experiment that only its developer can use.

### 💡 The Solution
1. 🤖 **Automatic labeling.** The batch mode labels an entire file with one click, which turns a long reading task into a short wait and gives you a starting point for deeper reading. You can first look at the dashboard to understand the general response, and then open the downloaded table to read the reviews that need more attention. Reviews with a confidence close to 50% are a good place to start, because the model found them hard to decide.
2. ⚖️ **One consistent rule.** Every review goes through the same cleaning steps, the same model, and the same 0.5 threshold, so the same text always receives the same label. This removes differences caused by who is reading or how long they have been reading. Consistent does not mean always correct, however, so the known weak points are listed in the System Limitations section.
3. 🖥️ **A simple web interface.** A text box, a file uploader, two charts, and a download button allow anyone to use the model from a browser. All the technical work, from cleaning the text to running the model, happens behind the page. On the live demo there is nothing to install, so a new user only needs to open the link and start typing or uploading.

> **What this app does not do:** it tells you whether reviews lean positive or negative, but it does not explain why viewers liked or disliked a movie, and it does not collect reviews from websites for you.

---

## 🧩 Tech Stack Highlights

| Layer | Tool | Role |
| :--- | :--- | :--- |
| **Interface** | Streamlit | Builds the page, the two tabs, the input widgets, and the download button using only Python. It also reruns the script after each interaction and keeps the batch result in the session state, so the table does not vanish when you click another button |
| **Deep learning** | TensorFlow and Keras | Load the saved LSTM model and run the predictions. The Keras version is pinned to match the version that saved the model, which avoids loading problems |
| **Text cleaning** | `re` and NLTK | Remove noise and stopwords, then reduce words to their base form. This keeps the words that are passed to the model in the same form as the words it saw during training |
| **Data handling** | Pandas and `openpyxl` | Read CSV and Excel files, add the result columns, and export the table. Your original columns stay in the table, so the output can still be matched with your own records |
| **Visualization** | Plotly Express | Draws the interactive donut chart and histogram. The charts support hovering and zooming, which makes the numbers easier to inspect than in a static image |
| **Serialization** | joblib and HDF5 | Store the fitted tokenizer and the trained model. Because both files are saved in the repository, the app can predict right away without training anything again |
| **Caching** | `st.cache_resource` | Loads the model once, so it is not reloaded on every click. This saves time and memory, since Streamlit would otherwise repeat the loading every time the page reruns |

---

## 🚀 How the App Works

### 🧹 1. Cleaning the Text
Real reviews often contain things that do not help the model, such as web links, `<br />` tags, numbers, emojis, and stretched words like "soooo". The app first expands negative contractions ("isn't" becomes "is not"), then removes or normalizes the noise, converts the text to lowercase, removes common English words known as stopwords while keeping "no", "not", and "nor", and applies lemmatization, which changes a word to its base form (for example, "movies" becomes "movie"). These are the same steps that were applied to the training data, so the model receives text in the form it already knows.

### 🔢 2. Turning Words into Numbers
A neural network cannot read words directly, so a tokenizer replaces each word with a number from a vocabulary of the 5,000 most frequent words, and any word outside that vocabulary is marked as unknown. Every review is then made exactly 200 numbers long, either by adding zeros in front of a short review or by keeping only the first 200 words of a long one.

### 🧠 3. Predicting the Sentiment
The sequence passes through an embedding layer that starts from GloVe word vectors, then through two Bidirectional LSTM layers, and finally through a single output neuron that produces a score between 0 and 1. A score of **0.5 or higher** is labeled **Positive**, and anything lower is labeled **Negative**.

### 📏 4. Reading the Confidence Score
For a positive result, the confidence is the model's score itself, while for a negative result it is one minus that score, so the number shown is always between 50% and 100%. A value close to 50% means the model could hardly decide, and a high value means it leans strongly toward its label, although this is still not a guarantee that the label is correct.

### 🔄 End to End Flowchart

```mermaid
flowchart TD
    A{"Choose a tab"} -- "Single Text Input" --> B["Type a review"]
    A -- "Batch Processing" --> C["Upload CSV or Excel"]
    C --> D["Check the 'review' column and drop empty rows"]
    B --> E["Clean the text"]
    D --> E
    E --> F["Tokenize and pad to 200"]
    F --> G["Bidirectional LSTM prediction"]
    G --> H["Label and confidence score"]
    H --> I["Single: colored result box"]
    H --> J["Batch: table preview, CSV download, dashboard"]
```

---

## 📊 Model Performance

The model reached **88.47% accuracy** on a test set of 10,166 reviews that were not used to fit it. The data came from the IMDB Dataset of 50K Movie Reviews, extended with 830 synthetic reviews that were written to include harder cases such as sarcasm and praise that turns into criticism. Because similar synthetic sentences can appear in both the training and test parts, this figure may be slightly optimistic for completely new text.

### 🧪 Example Results from the App

| Review | Sentiment | Confidence |
| :--- | :---: | :---: |
| *An absolute masterpiece. The acting was superb and the story kept me hooked from start to finish.* | Positive | 95.00% |
| *This movie was a complete waste of time. The story made no sense and the acting was wooden.* | Negative | 94.94% |
| *The first half was slow, but the second half turned out to be surprisingly good.* | Positive | 80.73% |
| *It was not bad, not great either. Just an average movie for a lazy afternoon.* | Negative | 85.42% |

The last example shows an important point: the app has no "Neutral" option, so a review that a person would call average still receives one of the two labels.

---

## 📷 Screenshots

### 🏡 Home Page
![Home UI](assets/home_ui.png)
*The landing page offers two tabs, one for typing a single review and one for uploading a file, and it shows a short quick start guide while the text box is still empty. The guide explains the two steps needed to get a first result, so a new visitor does not have to read any documentation before trying the app.*

### 😊 Positive Review
![Single Positive](assets/single_positive.png)
*A clearly favorable review is shown in a green box, together with the text that was analyzed and a confidence score of 95.00%. In this example, words that praise the acting and the story all point in the same direction, which is the kind of review the model handles well.*

### 😞 Negative Review
![Single Negative](assets/single_negative.png)
*A clearly unfavorable review is shown in a red box, so the difference between the two outcomes is visible at a glance. The score of 94.94% shows that the model leans clearly toward Negative for a review that complains about both the story and the acting.*

### 📂 File Upload
![Batch Upload](assets/batch_upload.png)
*After a valid file is uploaded, the Analyze Entire Dataset button appears and waits for you to start the process. The app has already checked that the `review` column exists at this point, so a file with the wrong format is stopped before any analysis runs.*

### 📋 Batch Result
![Batch Result](assets/batch_result.png)
*The page previews the first five rows with their new Sentiment and Confidence columns, and the full table can be downloaded with the button below it. The preview is meant for a quick check that the file was read correctly, and the downloaded CSV is the place to look at every row.*

### 📈 Dashboard
![Batch Dashboard](assets/batch_dashboard.png)
*For the 20 sample reviews, the donut chart shows 55% positive and 45% negative, while the histogram shows how the confidence scores are spread. All of the confidence values fall between about 0.81 and 0.96, so the model was not sitting right at the decision line for any of these examples.*

---

## 🏗️ Project Structure

```text
├── app.py                               # Streamlit page: inputs, results, dashboard, error handling
├── function.py                          # Model loading, text cleaning, prediction, session state
├── requirements.txt                     # Pinned Python dependencies
├── models/
│   ├── model_sentiment_lstm.h5          # Trained Bidirectional LSTM model
│   └── IMDB_Sentiment_Tokenizer.joblib  # Fitted tokenizer
├── sample_data/
│   └── sample_reviews.csv               # 20 example reviews for the batch mode
├── assets/                              # Screenshots used in this README
├── LICENSE
└── README.md
```

---

## 💻 Installation & Usage

### 📋 Prerequisites
* **Python 3.9 to 3.12**, because the pinned TensorFlow version does not support Python 3.13. If you have a newer version installed, create the virtual environment with one of the supported versions, otherwise the dependency installation will fail.
* **pip**, which is used to install the dependencies. It normally comes together with Python, and it reads `requirements.txt` to install the exact library versions that the app expects. Make some free disk space available as well, because TensorFlow is a large library.
* **An internet connection at the first start**, so that NLTK can download its `stopwords` and `wordnet` word lists if they are not on your computer yet. This download only happens when the word lists are missing, and no account or API key is needed for it.

### 🛠️ Run It Locally

#### 1. Clone the Repository
```bash
git clone https://github.com/viochris/imdb-sentiment-lstm-streamlit.git
cd imdb-sentiment-lstm-streamlit
```

#### 2. Create and Activate a Virtual Environment
```bash
python -m venv venv

# Windows
.\venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Run the App
Run this command from the project folder, because the model files are loaded with relative paths.
```bash
streamlit run app.py
```
Then open `http://localhost:8501` in your browser. The first start takes longer than usual because TensorFlow and the model have to be loaded.

### 🧭 How to Use It

**Analyzing one review:** open the **📝 Single Text Input** tab, write a review in English, and click **Analyze Text**. Complete sentences with a clear opinion usually work better than one or two words, because they give the model more context.

**Analyzing a file:** open the **📊 Batch Processing (CSV/Excel)** tab, upload your file, and click **Analyze Entire Dataset**. You can try this immediately with `sample_data/sample_reviews.csv`, and afterwards use **Download Processed CSV** to save the full result.

### 📑 File Rules
* The file must have a column named exactly `review`, and any other column is kept in the output. The name is case sensitive, so a header such as `Review` or `REVIEW` will be rejected with an error message. Other columns, such as dates or IDs, do not affect the prediction.
* Only the first sheet of an Excel file is read, so your data should be placed there. Other sheets in the same workbook are ignored without a warning, so check the sheet order before uploading if your workbook has several of them.
* Rows with an empty review are removed, which means the result can have fewer rows than the file you uploaded. This includes cells that contain only spaces, since there is no text to judge. Keeping an ID column in your file helps you match each result with its original row.
* Only the first 200 words that remain after cleaning are used, so an opinion at the very end of a long review may be missed. Most of the common filler words are already removed before this limit is applied, but very detailed reviews can still be cut. If the final verdict matters, consider placing it in a shorter text and checking it separately.

---

## ✅ Conclusion

This project turns a trained sentiment model into an application that can be used from a browser, both for checking one review and for labeling a whole file. It works well for getting a quick picture of clearly positive and clearly negative movie reviews, while mixed opinions, negations, and sarcasm still need to be read by a person. The sections below describe the strengths, the current limitations, and the improvements that would come next.

---

## 💪 Strengths
* **Self-contained and light.** The model ships with the repository, and the text you analyze is processed by the server running the app without being sent to an outside AI service. There is no key to manage, no usage quota from an AI provider, and no extra model download. This also makes the project easier to run and study on an ordinary computer.
* **Useful for more than one review.** The batch mode, dashboard, and CSV export make the result easy to summarize and reuse in other work. A user can move from a raw list of comments to a labeled table and a visual summary in a few clicks. The output can then be used directly in a spreadsheet or a presentation.
* **Consistent processing.** Both modes use the same cleaning function and the same model, so a review is judged the same way in either tab. This means that a review tested in the text box behaves the same way when it is part of a file. It also makes unexpected results easier to investigate, because you can copy one row and try it on its own.
* **Simple, separated code.** The interface is kept in `app.py`, while loading, cleaning, and prediction are kept in `function.py`. This separation makes the project easier to read, since you can understand the page layout without going through the model logic. It also means one side can be changed with little effect on the other.

---

## ⚠️ System Limitations
* **Short reviews and negations are unreliable.** The words "no", "not", and "nor" are kept during cleaning, but keeping them does not guarantee that the model understands them. For example, "This movie is not good" is still labeled Positive with a confidence of 50.80%, which is close to a coin flip, and even "This movie is good" reaches only 55.34%. Very short inputs give the model little to work with, so write complete sentences and treat any score near 50% as undecided.
* **Only two classes.** Neutral and mixed opinions are still forced into Positive or Negative. A review that praises and criticizes a movie in equal measure will still be placed on one side, sometimes with fairly high confidence. For that reason, the donut chart should be read as a split between two labels and not as a full picture of audience opinion.
* **Difficult writing styles.** Sarcasm and reviews that begin negatively but end positively (or the reverse) can be misjudged. Sarcasm uses positive words to express a negative view, and a change of opinion halfway through a review requires the model to weigh both parts correctly. A human reader is still better at catching these cases.
* **English movie reviews only.** The model was trained for this kind of text, so results for other languages, products, or services are not reliable. The cleaning step also removes characters that are not English letters, which can leave little useful text from other languages. A confident label on such input should not be trusted.
* **Limited vocabulary.** Words outside the 5,000 most frequent ones are treated as unknown, which affects reviews that use rare words or slang. The model then knows only that some word was there, not what it meant. If a strong opinion is expressed mainly through such words, the prediction may be weak or wrong.
* **Large files need memory.** The whole file is processed at once, so a very large upload may fail on a small server. If this happens, split the file into several smaller ones and analyze them one at a time. The free hosting used for a demo has tighter limits than a typical personal computer.

---

## 🔮 Future Work
* **Improve short and negated sentences** by adding short reviews to the training data, including pairs that differ only by a negation such as "good" and "not good". The model learned mostly from longer reviews, which may be why very short inputs receive scores close to 50%. A new model should be tested on these pairs before it replaces the current one. There is no guarantee that this will solve every case, so the comparison has to be measured.
* **Add a Neutral or Mixed class** for reviews that contain both praise and criticism. This would need training examples that carry the new label, since the current model only learned two answers. It would make the summary more faithful for reviews that are not clearly on one side.
* **Explain each prediction** by highlighting the words that pushed the score up or down. Users could then see why a review received its label and notice when the model relied on the wrong words. This would also help in deciding which limitation to fix first.
* **Let users choose the column and sheet**, so that files do not have to follow one fixed format. Two simple selection boxes after the upload would be enough for this. Users could then analyze an existing export without renaming headers or moving sheets first.

---

## 📄 License
This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---
**Author:** [Silvio Christian Joe](https://www.linkedin.com/in/silvio-christian-joe)

*"Turning thousands of opinions into one clear signal."*
