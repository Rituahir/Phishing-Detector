from urllib.parse import urlparse
import re

def extract_features(url):

    url = url.lower()

    suspicious_words = [
        "login","verify","update","bank",
        "secure","account","password",
        "confirm","wallet","signin"
    ]

    score = 0

    if any(word in url for word in suspicious_words):
        score += 2

    if "@" in url:
        score += 2

    if url.count('.') > 3:
        score += 1

    if "-" in url:
        score += 1

    if len(url) > 75:
        score += 1

    # Convert score into phishing / legitimate signal
    if score >= 3:
        return [1]*30   # phishing-like features
    else:
        return [-1]*30  # legitimate-like features