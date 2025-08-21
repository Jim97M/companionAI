from __future__ import annotations
from dataclasses import dataclass
from typing import List, Dict, Any, Tuple
import json, os
from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

@dataclass
class IntentExample:
    text: str
    label: str

def load_intents(path: str) -> Tuple[List[IntentExample], Dict[str, List[str]]]:
    raw = json.load(open(path))
    examples: List[IntentExample] = []
    for label, obj in raw.items():
        if 'utterances' in obj:
            for u in obj['utterances']:
                examples.append(IntentExample(text=u, label=label))
    return examples, raw

def train_pipeline(intents_json: str, model_out: str) -> Dict[str, Any]:
    examples, intents = load_intents(intents_json)
    X = [e.text for e in examples]
    y = [e.label for e in examples]

    pipe = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1,2), min_df=1)),
        ("clf", LogisticRegression(max_iter=1000))
    ])

    if len(X) >= 4:
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
        pipe.fit(Xtr, ytr)
        print(classification_report(yte, pipe.predict(Xte)))
    else:
        pipe.fit(X, y)

    os.makedirs(os.path.dirname(model_out), exist_ok=True)
    joblib.dump({"pipeline": pipe, "intents": intents}, model_out)
    return {"path": model_out}

def predict_intent(model_path: str, text: str) -> Dict[str, Any]:
    bundle = joblib.load(model_path)
    pipe: Pipeline = bundle["pipeline"]
    intents: Dict[str, Any] = bundle["intents"]
    label = pipe.predict([text])[0]
    proba = max(pipe.predict_proba([text])[0])
    return {"label": label, "proba": float(proba), "intents": intents}

# TODO: Keras version (optional)
# - Replace scikit-learn classifier with a small Keras model if you want to use TensorFlow/Keras.
