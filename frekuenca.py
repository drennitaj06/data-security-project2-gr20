from collections import Counter
from vigenere import ALPHABET, pastro_tekstin

    'M': 0.041, 'U': 0.038, 'K': 0.031, 'O': 0.029, 'D': 0.028,

def nderto_modelin_frekuencor(text, smoothing=1.0):
    cleaned = pastro_tekstin(text)
    counts = Counter(cleaned)
    total = sum(counts.values())

    if total == 0:
        return {ch: 1.0 / 26 for ch in ALPHABET}

    denom = total + smoothing * 26
    return {ch: (counts.get(ch, 0) + smoothing) / denom for ch in ALPHABET}