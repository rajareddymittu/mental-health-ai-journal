
from transformers import pipeline

classifier = None

def get_classifier():
    global classifier
    if classifier is None:
        print("Loading emotion classifier model (first use)...")
        classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", top_k=None)
    return classifier

def analyze_emotion(text: str):
    clf = get_classifier()
    res = clf(text)[0]
    return {r['label']: round(r['score'],3) for r in res}
