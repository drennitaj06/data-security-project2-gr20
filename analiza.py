from collections import Counter
from math import log
from itertools import product
from vigenere import ALPHABET, pastro_tekstin, dekripto


COMMON_BIGRAMS = {
    "NE", "TE", "ME", "SE", "KE", "KA", "RA", "RE", "SH", "DH", "NJ", "LL",
    "EN", "ER", "AN", "AR", "ET", "IM", "IT", "UR", "PR", "TA", "SI", "NG"
}

COMMON_TRIGRAMS = {
    "DHE", "NJE", "PER", "SHQ", "KJO", "KET", "MIR", "JAN", "SHE", "GJU",
    "KUR", "THE", "PRA", "JEN", "NGA", "ESH", "IST", "VET"
}


def _score_shift(segment, expected_probs, shift):
    """
    Score për një zhvendosje të vetme.
    Sa më i vogël, aq më i mirë.
    Kombinon:
    - negative log-likelihood
    - chi-square
    - bonus për bigram/trigram të zakonshme
    """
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
        bg = s[i:i + 2]
        if bg in COMMON_BIGRAMS:
            bonus -= 0.35

    for i in range(len(s) - 2):
        tg = s[i:i + 3]
        if tg in COMMON_TRIGRAMS:
            bonus -= 0.8

    return nll + 0.08 * chi2 + bonus


def gjej_top_shifts(segment, expected_probs, top_n=3):
    """
    Kthen top N zhvendosjet më të mira për një segment.
    """
    scores = []
    for shift in range(26):
        score = _score_shift(segment, expected_probs, shift)
        scores.append((shift, score))

    scores.sort(key=lambda x: x[1])
    return [s[0] for s in scores[:top_n]]


def score_plaintext(text, expected_probs):
    """
    Score global për plaintext-in e dekriptuar.
    """
    cleaned = pastro_tekstin(text)
    if not cleaned:
        return float("inf")

    nll = 0.0
    for ch in cleaned:
        p = expected_probs.get(ch, 1e-12)
        nll -= log(p)

    bonus = 0.0
    for i in range(len(cleaned) - 1):
        bg = cleaned[i:i + 2]
        if bg in COMMON_BIGRAMS:
            bonus -= 0.15

    for i in range(len(cleaned) - 2):
        tg = cleaned[i:i + 3]
        if tg in COMMON_TRIGRAMS:
            bonus -= 0.35

    return nll + bonus


def gjej_celesin(ciphertext, gjatesia_celesit, expected_probs, top_n=3):
    """
    Rikthen çelësin kur dihet gjatësia e tij.
    Përdor kombinim të kandidatëve lokalë dhe score global.
    """
    ciphertext = pastro_tekstin(ciphertext)

    if gjatesia_celesit <= 0:
        raise ValueError("Gjatësia e çelësit duhet të jetë pozitive.")

    if not ciphertext:
        raise ValueError("Ciphertext-i i pastruar është bosh.")

    if gjatesia_celesit > len(ciphertext):
        raise ValueError("Gjatësia e çelësit nuk mund të jetë më e madhe se teksti.")

    segments = [ciphertext[i::gjatesia_celesit] for i in range(gjatesia_celesit)]
    kandidatet_per_segment = [
        gjej_top_shifts(seg, expected_probs, top_n=top_n)
        for seg in segments
    ]

    best_key = None
    best_score = float("inf")

    for shifts in product(*kandidatet_per_segment):
        key = "".join(ALPHABET[s] for s in shifts)
        plaintext_candidate = dekripto(ciphertext, key)
        score = score_plaintext(plaintext_candidate, expected_probs)

        if score < best_score:
            best_score = score
            best_key = key

    return best_key