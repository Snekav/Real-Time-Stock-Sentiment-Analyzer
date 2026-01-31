
# 📊 Real-Time Stock Sentiment Analyzer
The Real-Time Stock Sentiment Analyzer is a full-stack data engineering + machine learning project that simulates how financial companies analyze live news or social media text to understand market sentiment (positive, negative, neutral) for stock tickers like AAPL, TSLA, GOOG, etc.

This project demonstrates how real-world trading platforms, hedge funds, fintech startups, and analytics teams build pipelines that:

- Ingest live data

- Run ML models

- Store results in databases

- Visualize insights on dashboards

# 🏗️ Architecture (How It Works
[ News / Text Stream ]

↓

[ Ingestion Service ] (stream.py)
↓ HTTP POST
[ FastAPI ML API ] (/predict)
↓
[ FinBERT Model ]
↓
[ MySQL Database ]
↓
[ Streamlit Dashboard ]## ⚙️ Tech Stack

| Layer          | Technology                     |
|---------------|--------------------------------|
| Language       | Python                          |
| ML Model       | FinBERT (HuggingFace)           |
| API            | FastAPI + Uvicorn               |
| Database       | MySQL                           |
| Dashboard      | Streamlit                       |
| Visualization  | Altair, Pandas                  |

## 🔄 How Data Enters Automatically (IMPORTANT)

You do NOT manually insert data into MySQL.

What happens instead:

- stream.py sends live text (news-like data)

- FastAPI /predict receives it

- FinBERT predicts sentiment

- Result is saved to MySQL

- Streamlit dashboard auto-refreshes

- This simulates real market data feeds.

## Run Locally

Clone the project
```bash
  git clone https://link-to-project
```


- Activate virtual environment

- Start FastAPI server

```bash
  python -m uvicorn api.main:app --reload
```

- Start ingestion (live stream)

```bash
python ingestion/stream.py
```

- Start dashboard

```bash
  streamlit run dashboard/app.py
```


## 📊 Dashboard Features

- Live sentiment table

- Auto-refresh every few seconds

- Ticker-based filtering

- Time-series sentiment tracking

- Looks and behaves like a real analytics web app.

## Screenshots

<img width="1918" height="1013" alt="sentiment1" src="https://github.com/user-attachments/assets/09564245-71d1-41c5-89af-3a7022c589b5" />

