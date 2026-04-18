from collections import Counter
from math import log
from itertools import product
from vigenere import ALPHABET, pastro_tekstin, dekripto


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

    return nll + 0.1 * chi2


def gjej_top_shifts(segment, expected_probs, top_n=3):
    scores = []
    for shift in range(26):
        score = _score_shift(segment, expected_probs, shift)
        scores.append((shift, score))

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

        score = sum(-log(expected_probs.get(ch, 1e-12)) for ch in plaintext)

        if score < best_score:
            best_score = score
            best_key = key

    return best_key