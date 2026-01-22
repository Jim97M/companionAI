import json, joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Load training data
with open("data/training_data.json", "r") as f:
    data = json.load(f)

patterns, labels = [], []
intents_map = {}

# Loop through intents
for item in data["intents"]:
    tag = item["tag"]
    intents_map[tag] = {"responses": item["responses"]}  # keep responses
    for pattern in item["patterns"]:
        patterns.append(pattern)
        labels.append(tag)

# Train pipeline
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression(max_iter=1000))
])
pipeline.fit(patterns, labels)

# Save pipeline + intents
joblib.dump({
    "pipeline": pipeline,
    "intents": intents_map
}, "models/intent_pipeline.joblib")

print("✅ intent_pipeline.joblib saved successfully")
