from transformers import pipeline

# loads once when the server starts — takes ~30 seconds first time
classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=None
)

SENSATIONAL_EMOTIONS = {"fear", "anger", "disgust", "surprise"}

def score_headline(headline):
    results = classifier(headline)[0]
    score = 0
    for item in results:
        if item["label"].lower() in SENSATIONAL_EMOTIONS:
            score += item["score"]
    return round(score * 10, 2)  # 0–10 scale

def score_source(headlines):
    if not headlines:
        return 0
    scores = [score_headline(h) for h in headlines]
    return round(sum(scores) / len(scores), 2)