# Temporal-Semantics: Simplified Major Project

A beginner-friendly Flask + machine-learning demonstration inspired by the broad research theme of era-aware social-media text analysis.

## Important research and safety note

This is **not** a reproduction of the original Temporal-Semantics architecture. The implementation replaces the paper's advanced encoder, temporal emotion graphs, context-gating and boosted classifier with:
- TF-IDF text features
- Logistic Regression
- Simple keyword-count indicators for the dashboard
- A user-selected era field shown as contextual metadata

The included `data/demo_dataset.csv` is a tiny **synthetic demonstration dataset**. It is not a validated clinical dataset, is not representative of real social-media posts, and must not be used to claim real-world detection performance. Its predictions are only to demonstrate that the software pipeline works.

This application is not a clinical tool, does not diagnose anyone, and cannot determine whether an individual is safe or at immediate risk. Do not use it to monitor or make decisions about real people.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Start the application:

```bash
python app.py
```

6. Open `http://127.0.0.1:5000` in your browser.

The model is trained automatically from the synthetic demo CSV on first run and saved in `models/demo_model.joblib`.

## Project structure

```text
temporal_semantics_major_project/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── demo_dataset.csv
├── models/
├── app/
│   ├── templates/
│   │   ├── index.html
│   │   └── about.html
│   └── static/
│       ├── css/style.css
│       └── js/main.js
└── reports/
    └── research_paper_draft.md
```

## Model workflow

Social-media text -> cleaning -> TF-IDF -> Logistic Regression -> experimental text category.

The era selector is currently recorded and displayed as metadata. It does not alter the model prediction. The emotion indicators are transparent keyword counts, not a trained emotion classifier.

## Before writing final results in your report

Replace the synthetic dataset with a legally accessible, properly labelled dataset whose licence permits your research use. Verify the target labels, dates, class definitions and source. Then:
- split data into train/test sets without leakage;
- evaluate using precision, recall, F1 and confusion matrix;
- report the dataset source and licence;
- report the limitations and class imbalance;
- never copy the reference paper's metrics as your own.

## Suggested viva explanation

"We developed a simplified text-classification prototype inspired by the research theme. Instead of reproducing the original deep semantic encoder and temporal graph-gating architecture, our prototype uses TF-IDF and Logistic Regression. The interface retains era selection and separate text/context analysis panels. The current included data is synthetic and used only to validate the software workflow."
