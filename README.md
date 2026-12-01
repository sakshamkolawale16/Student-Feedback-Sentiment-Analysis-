# Student Feedback Sentiment Analysis

**Group:** 12  
**Team members:**  
- Saksham Kolawale — 12525018 (coding, dataset preparation, model training)
- Himanshu — 12511887 (frontend development, testing, documentation)

## Overview
A Streamlit application that uses Natural Language Processing (NLP) and a machine-learning pipeline to classify written student feedback into Positive, Negative, and Neutral categories. It includes a student feedback portal and administrative analytics interface.

## Dataset
The project includes `feedback.csv`, a group-prepared sample dataset containing 45 labelled feedback records. Columns:
- `feedback`: text comment
- `sentiment`: target label

Class distribution: 15 positive, 15 negative, and 15 neutral records. This is a small, manually prepared academic dataset; it is not an externally sourced or representative institutional dataset.

## Technology and model
- Python, Streamlit, Pandas, SQLite
- NLTK text preprocessing (lowercasing, removal of non-alphabetic characters, tokenization, English stop-word removal, lemmatization)
- TF-IDF text vectorization
- Logistic Regression classifier
- Plotly visualizations
- Joblib model serialization

## Requirements
Python 3.10 or later is recommended. Install dependencies:

```bash
py -m pip install -r requirements.txt
```

The preprocessing module downloads the NLTK `stopwords` and `wordnet` resources on first run. An internet connection may be needed for this initial download.

## Run the application
1. Extract this ZIP file.
2. Open a terminal in the extracted project folder.
3. Install the packages using the command above.
4. Start the Streamlit app:

```bash
py -m streamlit run app.py
```

If `py` is not available on your system, use `python -m pip install -r requirements.txt` and `python -m streamlit run app.py`.

## Train or evaluate the model
Train and save the model:

```bash
py train_model.py
```

Run model evaluation:

```bash
py model_evaluation.py
```

The trained model is stored at `models/sentiment_model.pkl`. The app may create its SQLite database locally when feedback is submitted.

## Evaluation results recorded from the application screenshot
- Accuracy: 22.22%
- Precision: 23.33%
- Recall: 22.22%
- F1-score: 21.67%

These are the values displayed by the submitted application screenshot. They are low and should be interpreted cautiously because the dataset is small. The project is an academic prototype, not a production-ready sentiment classifier.

## Important limitations
- Only 45 manually prepared feedback records are included.
- The dataset may not represent the language, vocabulary, or diversity of real student feedback.
- Performance should be improved using a larger, independently labelled dataset and further model comparison and validation.
- The prototype's demo admin authentication should be replaced with secure secrets/authentication before public production use.
- SQLite storage on an ephemeral cloud deployment may not persist reliably; production deployment should use managed persistent storage.

## Project files
- `app.py` — Streamlit user interface and application logic
- `preprocess.py` — text cleaning function
- `train_model.py` — model training and serialization
- `model_evaluation.py` — evaluation metrics
- `performance.py` — supporting model performance code
- `feedback.csv` — labelled sample dataset
- `models/sentiment_model.pkl` — saved trained pipeline
- `requirements.txt` — Python dependencies
