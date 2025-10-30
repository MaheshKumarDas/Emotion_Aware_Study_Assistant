import re
from collections import defaultdict
import heapq

def tokenize_sentences(text):
    # naive sentence splitter
    sentences = re.split(r'(?<=[.!?]) +', text)
    return [s.strip() for s in sentences if s.strip()]

def build_word_freq(text):
    words = re.findall(r'\w+', text.lower())
    stopwords = set([
        'the','is','and','in','to','of','a','an','that','this','it','for','on','as','are','with','by','be','or','from','at','which'
    ])
    freq = defaultdict(int)
    for w in words:
        if w in stopwords:
            continue
        freq[w] += 1
    # normalize
    if not freq:
        return freq
    maxf = max(freq.values())
    for k in freq:
        freq[k] = freq[k] / maxf
    return freq

def summarize_text(text, max_sentences=3):
    sentences = tokenize_sentences(text)
    if len(sentences) <= max_sentences:
        return " ".join(sentences)
    freq = build_word_freq(text)
    # score sentences
    sent_scores = {}
    for s in sentences:
        words = re.findall(r'\w+', s.lower())
        score = 0
        for w in words:
            score += freq.get(w, 0)
        sent_scores[s] = score / (len(words)+1)
    # pick top sentences
    top = heapq.nlargest(max_sentences, sent_scores, key=sent_scores.get)
    # preserve original order
    top_sorted = [s for s in sentences if s in top]
    return " ".join(top_sorted)
