from textblob import TextBlob
import re

# simple keyword mapping for educational emotions
EMOTION_KEYWORDS = {
    "confused": ["don't understand", "dont understand", "i don't get", "i cant", "i can't", "not clear", "confused", "don't know", "dont know", "what does", "how to"],
    "stressed": ["tired", "stressed", "frustrat", "give up", "overwhelmed", "too hard", "panic", "anxious"],
    "motivated": ["got it", "understood", "i can do", "i did it", "great", "awesome", "nice", "love"],
}

def normalize(text: str) -> str:
    txt = text.lower()
    txt = re.sub(r"\s+", " ", txt)
    return txt

def keyword_emotion(text: str):
    t = normalize(text)
    for emo, keys in EMOTION_KEYWORDS.items():
        for k in keys:
            if k in t:
                return emo
    return None

def detect_emotion(text: str) -> str:
    """
    Returns one of: 'confused', 'stressed', 'motivated', 'neutral'
    Combines TextBlob polarity + keyword mapping for simple, robust detection.
    """
    t = normalize(text)
    # check keywords first
    kw = keyword_emotion(t)
    if kw:
        return kw

    # fallback to TextBlob polarity
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity  # -1..1
    if polarity <= -0.25:
        return "stressed"
    elif polarity >= 0.25:
        return "motivated"
    else:
        # neutral but could be confusion if contains question words
        if "?" in text or any(word in t for word in ["how", "what", "why", "explain", "example"]):
            return "confused"
        return "neutral"
