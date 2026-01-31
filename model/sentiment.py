# model/sentiment.py
from transformers import pipeline

# Load ONCE at startup
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="ProsusAI/finbert"
)

def get_sentiment(text: str):
    result = sentiment_pipeline(text)[0]  # <- VERY IMPORTANT [0]

    return {
        "label": result["label"],
        "score": float(result["score"])
    }
