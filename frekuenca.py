from collections import Counter
from vigenere import ALPHABET, pastro_tekstin

def nderto_modelin_frekuencor(text, smoothing=1.0):
    cleaned = pastro_tekstin(text)
    counts = Counter(cleaned)
    total = sum(counts.values())

    if total == 0:
        return {ch: 1.0 / 26 for ch in ALPHABET}

    denom = total + smoothing * 26
    return {ch: (counts.get(ch, 0) + smoothing) / denom for ch in ALPHABET}

def analiza_frekuencore(text):
    cleaned = pastro_tekstin(text)
    total = len(cleaned)

    if total == 0:
        return {ch: 0.0 for ch in ALPHABET}

    counts = Counter(cleaned)
    return {ch: counts.get(ch, 0) / total for ch in ALPHABET}