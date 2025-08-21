# scripts/train_intent_pipeline.py
import joblib
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.pipeline import Pipeline
from sklearn.naive_bayes import MultinomialNB

# Sample training data
X = ["hello", "hi", "bye", "goodbye", "how are you"]
y = ["greeting", "greeting", "farewell", "farewell", "greeting"]

# Create pipeline
pipeline = Pipeline([
    ('vectorizer', CountVectorizer()),
    ('classifier', MultinomialNB())
])

pipeline.fit(X, y)

# Save pipeline
joblib.dump({'pipeline': pipeline, 'intents': {
    'greeting': {"responses": ["Hi there!", "Hello!"]},
    'farewell': {"responses": ["Goodbye!", "See you later!"]}
}}, "models/intent_pipeline.joblib")

print("✅ intent_pipeline.joblib saved successfully")

