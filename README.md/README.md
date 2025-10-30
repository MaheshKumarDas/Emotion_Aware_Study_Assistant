# Emotion-Aware Personalized Study Assistant

**Author:** Mahesh Kumar Das  
**Roll Number:** 24167011
**Semester:** 3rd (M.Tech CSE - AI & DS)

## About
A simple Streamlit prototype that detects student emotion from text (confused, stressed, motivated, neutral) and provides a tailored response + extractive summary. This is a minimal working demo for the first review.

## Files
- `app.py` - Streamlit application
- `emotion_detection.py` - simple emotion detection logic (TextBlob + custom keywords)
- `preprocessing.py` - cleaning and PDF extraction (PyPDF2)
- `summarization.py` - quick extractive summarizer
- `requirements.txt` - Python dependencies

## How to run (local)
1. Create virtual env (recommended)
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   python -m textblob.download_corpora
   python -c "import nltk; nltk.download('punkt')"
