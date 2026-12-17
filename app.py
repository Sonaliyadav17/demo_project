
from flask import Flask, render_template, request, jsonify
from pathlib import Path
import joblib
import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "demo_dataset.csv"
MODEL_PATH = ROOT / "models" / "demo_model.joblib"

app = Flask(
    __name__,
    template_folder="app/templates",
    static_folder="app/static"
)


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"@\w+|#\w+", " ", text)
    text = re.sub(r"[^a-z\s']", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def train_demo_model():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    data = pd.read_csv(DATA_PATH)

    required_columns = {"text", "label"}

    if not required_columns.issubset(data.columns):
        raise ValueError(
            "Dataset must contain 'text' and 'label' columns."
        )

    model = Pipeline([
        ("tfidf", TfidfVectorizer(
            preprocessor=clean_text,
            stop_words="english",
            ngram_range=(1, 2),
            max_features=2500
        )),
        ("classifier", LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            random_state=42
        ))
    ])

    model.fit(data["text"], data["label"])

    MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    joblib.dump(model, MODEL_PATH)

    return model


def get_model():
    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)

    return train_demo_model()


model = get_model()


def emotion_indicators(text):
    terms = {
        "Sadness": [
            "sad", "cry", "unhappy", "hurt", "empty", "down"
        ],
        "Hopelessness": [
            "hopeless", "future", "pointless", "never", "stuck"
        ],
        "Loneliness": [
            "alone", "lonely", "isolated", "nobody", "friend"
        ],
        "Worthlessness": [
            "worthless", "useless", "failure", "burden"
        ],
        "Anger": [
            "angry", "hate", "frustrated", "furious"
        ]
    }

    lower = clean_text(text)
    found = {}

    for emotion, words in terms.items():
        count = sum(
            len(re.findall(r"\b" + re.escape(word) + r"\b", lower))
            for word in words
        )

        found[emotion] = count

    return found


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    payload = request.get_json(silent=True) or request.form

    text = str(payload.get("text", "")).strip()
    era = str(payload.get("era", "Post-COVID"))

    if len(text) < 3:
        return jsonify({
            "error": "Please enter a little more text to analyse."
        }), 400

    if len(text) > 3000:
        return jsonify({
            "error": "Please keep the text under 3,000 characters."
        }), 400

    pred = int(model.predict([text])[0])

    probs = model.predict_proba([text])[0]
    score = float(probs[1]) * 100

    indicators = emotion_indicators(text)

    top_indicators = sorted(
        indicators.items(),
        key=lambda x: x[1],
        reverse=True
    )

    active = [
        name for name, count in top_indicators if count > 0
    ]

    return jsonify({
        "category": (
            "Higher textual indicators"
            if pred == 1
            else "Lower textual indicators"
        ),
        "score": round(score, 1),
        "era": era,
        "indicators": indicators,
        "active_indicators": active[:3],
        "notice": (
            "Experimental text classification only. "
            "This is not a clinical assessment or a reliable "
            "measure of a person's safety."
        )
    })


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=False)
