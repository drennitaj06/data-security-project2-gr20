from collections import Counter
from math import log
from itertools import product
from vigenere import ALPHABET, pastro_tekstin, dekripto


COMMON_BIGRAMS = {
    "NE", "TE", "ME", "SE", "KE", "KA", "RA", "RE"
}

COMMON_TRIGRAMS = {
    "DHE", "NJE", "PER", "SHQ"
}


def score_plaintext(text, expected_probs):
    cleaned = pastro_tekstin(text)

    nll = 0.0
    for ch in cleaned:
        nll -= log(expected_probs.get(ch, 1e-12))

    return nll


def _score_shift(segment, expected_probs, shift):
    if not segment:
        return float("inf")

    decrypted = []
    for ch in segment:
        idx = ALPHABET.index(ch)
        plain = ALPHABET[(idx - shift) % 26]
        decrypted.append(plain)

    nll = 0.0
    for ch in decrypted:
        p = expected_probs.get(ch, 1e-12)
        nll -= log(p)

    counts = Counter(decrypted)
    n = len(decrypted)
    chi2 = 0.0

    for ch in ALPHABET:
        o = counts.get(ch, 0)
        e = expected_probs.get(ch, 0.0) * n
        if e > 0:
            chi2 += ((o - e) ** 2) / e

    bonus = 0.0
    s = "".join(decrypted)

    for i in range(len(s) - 1):
        if s[i:i+2] in COMMON_BIGRAMS:
            bonus -= 0.3

    for i in range(len(s) - 2):
        if s[i:i+3] in COMMON_TRIGRAMS:
            bonus -= 0.7

    return nll + 0.1 * chi2 + bonus


def gjej_top_shifts(segment, expected_probs, top_n=3):
    scores = [(shift, _score_shift(segment, expected_probs, shift)) for shift in range(26)]
    scores.sort(key=lambda x: x[1])
    return [s[0] for s in scores[:top_n]]


def gjej_celesin(ciphertext, gjatesia_celesit, expected_probs):
    ciphertext = pastro_tekstin(ciphertext)

    segments = [ciphertext[i::gjatesia_celesit] for i in range(gjatesia_celesit)]
    kandidatet = [gjej_top_shifts(seg, expected_probs) for seg in segments]

    best_key = None
    best_score = float("inf")

    for shifts in product(*kandidatet):
        key = "".join(ALPHABET[s] for s in shifts)
        plaintext = dekripto(ciphertext, key)

        score = score_plaintext(plaintext, expected_probs)

        if score < best_score:
            best_score = score
            best_key = key

    return best_key