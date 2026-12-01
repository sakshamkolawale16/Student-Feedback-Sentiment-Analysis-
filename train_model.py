import os
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report
from preprocess import clean_text

DATA_PATH = 'feedback.csv'
data = pd.read_csv(DATA_PATH)
X = data['feedback'].astype(str).apply(clean_text)
y = data['sentiment'].astype(str).str.lower().str.strip()

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
model = Pipeline([
    ('tfidf', TfidfVectorizer(ngram_range=(1,2), sublinear_tf=True, min_df=1, max_features=5000)),
    ('classifier', LogisticRegression(max_iter=2000, C=3.0, class_weight='balanced'))
])
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print('MODEL ACCURACY:', round(accuracy_score(y_test, predictions)*100, 2), '%')
print('\nCLASSIFICATION REPORT:\n', classification_report(y_test, predictions, zero_division=0))
model.fit(X, y)
os.makedirs('models', exist_ok=True)
joblib.dump(model, 'models/sentiment_model.pkl')
print('Model saved successfully!')
