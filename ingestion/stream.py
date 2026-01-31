import time
import requests

DATA_STREAM = [
    ("AAPL", "Apple shares climb after strong iPhone sales in Q4"),
    ("TSLA", "Tesla stock drops amid concerns over declining EV demand"),
    ("GOOG", "Google announces new AI-powered search features"),
    ("MSFT", "Microsoft reports higher cloud revenue growth"),
    ("AMZN", "Amazon faces regulatory pressure in the EU"),
    ("META", "Meta stock surges after better-than-expected earnings"),
    ("NFLX", "Netflix subscriber growth slows in emerging markets"),
]

while True:
    for ticker, text in DATA_STREAM:
        payload = {
            "ticker": ticker,
            "text": text
        }

        requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload
        )

        time.sleep(4)
