# Temporal-Semantics: A Simplified Text Classification Prototype for Social Media Language Analysis

**Author:** [Student Name]  
**Department:** [Department / College]  
**Academic Year:** [Year]

## Abstract
This project presents a simplified software prototype for analysing social-media text using basic natural-language processing and supervised machine learning. The interface is inspired by research on temporal context and linguistic indicators. The current implementation uses text cleaning, TF-IDF feature extraction and Logistic Regression. A user-selected era is displayed as contextual metadata, while simple keyword groups provide transparent descriptive counts. The included dataset is synthetic and is used only to verify the software workflow. Therefore, no claim of real-world suicide-risk detection performance is made.

## 1. Introduction
Online text contains language that may reflect a person's emotional state. Studying such language computationally is a research problem with important ethical limitations. This project explores a small, interpretable text-classification prototype inspired by era-aware social-media analysis.

## 2. Problem Statement
To develop a basic web-based text-analysis prototype that demonstrates a complete machine-learning workflow while presenting temporal context and descriptive linguistic indicators.

## 3. Objectives
- Build a web interface for entering a text sample.
- Clean and transform text using TF-IDF.
- Train a Logistic Regression classifier.
- Display simple keyword-group counts.
- Present the selected era as contextual metadata.
- Document limitations and responsible-use requirements.

## 4. Proposed Methodology
1. Input: a fictional or de-identified text sample.
2. Preprocessing: lowercase conversion, removal of URLs, mentions and non-letter symbols.
3. Feature extraction: TF-IDF unigram and bigram representation.
4. Classification: Logistic Regression with balanced class weights.
5. Descriptive analysis: transparent keyword counts for selected linguistic groups.
6. Output: an experimental text category and dashboard visualisation.

## 5. Difference from the Reference Framework
The reference research proposes a more complex semantic and temporal architecture. This project does not implement MPNet, temporal emotion co-occurrence graphs, context-gated semantic fusion or the original boosted classifier. Those components are replaced by a simpler TF-IDF and Logistic Regression pipeline. The era selector is metadata only and does not condition the model.

## 6. Implementation
The backend is implemented in Python using Flask and Scikit-learn. The frontend uses HTML, CSS and JavaScript. Chart.js displays keyword-group counts. The application trains a demonstration model from a small synthetic CSV file on first launch.

## 7. Dataset and Evaluation
The included examples are synthetic and are not a validated dataset. They are unsuitable for scientific performance claims. For a research evaluation, a properly licensed, labelled dataset must be selected and documented. Evaluation should use a held-out test set and report precision, recall, F1-score and a confusion matrix. The final paper must report actual measured values only.

## 8. Ethical Considerations and Limitations
This prototype is not a diagnostic system, clinical assessment, crisis detector or reliable assessment of an individual's immediate safety. Language is ambiguous and context-dependent. False positives and false negatives are possible. The prototype must not be used to monitor, profile or make decisions about real people. Any future research dataset must be used under its licence and privacy requirements.

## 9. Conclusion
The project demonstrates a small end-to-end text-classification application with a research-inspired interface. It provides a foundation for learning preprocessing, feature extraction, classification and web integration. Its synthetic data and simplified architecture mean that it should be treated only as an academic software prototype until evaluated on an appropriate research dataset.

## References
[1] Add the complete bibliographic details of the supplied reference paper here.  
[2] Add the Scikit-learn documentation citation for TF-IDF and Logistic Regression.  
[3] Add the verified dataset citation and licence after dataset selection.
