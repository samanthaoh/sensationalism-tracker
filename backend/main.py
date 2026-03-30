from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fetch import get_headlines, SOURCES
from score import score_source, score_headline

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/leaderboard")
def leaderboard():
    results = []
    for source_id, source_name in SOURCES.items():
        headlines = get_headlines(source_id)
        avg_score = score_source(headlines)
        scored_headlines = [
            {"text": h, "score": score_headline(h)} for h in headlines
        ]
        results.append({
            "id": source_id,
            "name": source_name,
            "avg_score": avg_score,
            "headlines": scored_headlines
        })
    return sorted(results, key=lambda x: x["avg_score"], reverse=True)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=10000)