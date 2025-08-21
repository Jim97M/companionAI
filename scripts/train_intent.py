import joblib
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Example dummy training data
X = ["hello", "hi", "bye", "goodbye", "thanks"]
y = ["greeting", "greeting", "farewell", "farewell", "gratitude"]

# Build pipeline
pipeline = Pipeline([
    ('vectorizer', CountVectorizer()),
    ('classifier', LogisticRegression())
])
pipeline.fit(X, y)

# Define intents JSON-like structure
intents = {
    "greeting": {"responses": ["Hello!", "Hi there!", "Hey!"]},
    "farewell": {"responses": ["Goodbye!", "See you!", "Take care!"]},
    "gratitude": {"responses": ["You're welcome!", "No problem!", "Anytime!"]}
}

# Save as bundle
bundle = {
    "pipeline": pipeline,
    "intents": intents
}
joblib.dump(bundle, "models/intent_pipeline.joblib")

print("✅ intent_pipeline.joblib saved!")
