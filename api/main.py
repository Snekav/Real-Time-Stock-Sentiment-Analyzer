# api/main.py
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

from model.sentiment import get_sentiment
from database.db import get_connection

app = FastAPI(title="Pulse – Market Sentiment API")


class SentimentRequest(BaseModel):
    ticker: str
    text: str


@app.get("/")
def root():
    return {"status": "Pulse API running"}


@app.post("/predict")
def predict(request: SentimentRequest):
    # 1️⃣ Run model
    sentiment_result = get_sentiment(request.text)

    # 2️⃣ Save to MySQL
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO sentiment (ticker, sentiment, score, timestamp)
        VALUES (%s, %s, %s, %s)
        """,
        (
            request.ticker,
            sentiment_result["label"],
            sentiment_result["score"],
            datetime.utcnow()
        )
    )

    conn.commit()
    cursor.close()
    conn.close()

    # 3️⃣ Return response
    return {
        "ticker": request.ticker,
        "label": sentiment_result["label"],
        "score": sentiment_result["score"]
    }
