# Media Sensationalism Tracker

A real-time web app that scores news headlines from major outlets based on how emotionally charged or sensationalized they are.

## What it does

- Fetches live headlines from 8 major news outlets using the NewsAPI
- Runs each headline through a HuggingFace NLP model trained on emotion detection
- Scores each headline 0–10 based on the presence of fear, anger, disgust, and surprise
- Displays a live leaderboard ranked by average sensationalism score
- Click any outlet to expand and see individual headline scores

## Tech stack

- **Backend:** Python, FastAPI, HuggingFace Transformers, NewsAPI
- **Frontend:** React, CSS
- **ML Model:** `j-hartmann/emotion-english-distilroberta-base`

## Running locally

### Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm start
```

Make sure to add your NewsAPI key to `backend/fetch.py`.

## How the scoring works

Each headline is passed through a RoBERTa-based emotion classification model. The model returns confidence scores across 7 emotions. We sum the scores for emotionally manipulative emotions (fear, anger, disgust, surprise) and scale to a 0–10 range. Headlines are averaged per outlet to produce a source-level score.