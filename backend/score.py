from transformers import pipeline

# loads once when the server starts — takes ~30 seconds first time
classifier = pipeline(
    "text-classification",
    model="distilbert-base-uncased-finetuned-sst-2-english",
)

SENSATIONAL_EMOTIONS = {"fear", "anger", "disgust", "surprise"}

def score_headline(headline):
    result = classifier(headline)[0]
    # SST-2 returns POSITIVE or NEGATIVE sentiment
    # NEGATIVE sentiment = more sensational
    if result["label"] == "NEGATIVE":
        return round(result["score"] * 10, 2)
    return round((1 - result["score"]) * 10, 2)

def score_source(headlines):
    if not headlines:
        return 0
    scores = [score_headline(h) for h in headlines]
    return round(sum(scores) / len(scores), 2)