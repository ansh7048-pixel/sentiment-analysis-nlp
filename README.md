# Sentiment Analysis NLP - Academic / Practice Project

> B.Tech final-year level practice project for learning natural language processing. Sample/public text only.

## Overview
A sentiment classifier that labels reviews and social-media style text as positive, negative or neutral, comparing a lexicon baseline with TF-IDF machine learning.

## Problem
Businesses receive thousands of reviews and comments. Manual reading does not scale, and sentiment trends signal product and service quality.

## Features
- Text cleaning: lowercase, punctuation/URL removal, stop words
- Lexicon-based baseline scoring
- TF-IDF + Logistic Regression / Naive Bayes concepts
- Accuracy, precision, recall and confusion matrix evaluation
- Predict sentiment for new text with confidence concept

## Tech stack
Python, NLTK, scikit-learn, pandas

## Architecture
Raw text -> preprocessing -> TF-IDF features -> classifier -> sentiment label + confidence. sentiment.py contains the starter lexicon model.

## Setup
1. Clone the repository.
2. Run the starter: python sentiment.py
3. For the ML version: pip install scikit-learn pandas nltk and train on a labelled review dataset.

## Future scope
- Fine-tune a transformer (BERT) for context and sarcasm
- Aspect-based sentiment (price, quality, service)
- Dashboard showing sentiment trends over time
