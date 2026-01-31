import requests
from ingestion.stream import stream_tweets

API_URL = "http://127.0.0.1:8000/predict"

for tweet in stream_tweets("data/tweets.jsonl"):
    payload = {
        "ticker": tweet["ticker"],
        "text": tweet["text"],
        "timestamp": tweet["created_at"]
    }
    requests.post(API_URL, params=payload)
