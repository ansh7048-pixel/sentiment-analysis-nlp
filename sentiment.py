"""Academic practice project: lexicon sentiment baseline.
Next step: TF-IDF + Logistic Regression on labelled reviews.
"""
import re

POSITIVE = {"good", "great", "excellent", "love", "happy", "best", "amazing", "fast"}
NEGATIVE = {"bad", "poor", "terrible", "hate", "worst", "slow", "broken", "disappointed"}

def analyse(text):
    words = re.findall(r"[a-z]+", text.lower())
    score = sum(1 for w in words if w in POSITIVE) - sum(1 for w in words if w in NEGATIVE)
    label = "positive" if score > 0 else "negative" if score < 0 else "neutral"
    return label, score

if __name__ == "__main__":
    samples = [
        "Great product, fast delivery, I love it",
        "Poor quality and very slow support",
        "The package arrived on Tuesday",
    ]
    for sample in samples:
        print(sample, "->", analyse(sample))
