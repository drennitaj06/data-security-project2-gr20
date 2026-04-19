import unicodedata
import random

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def normalizo_shkronjen(ch):
    """
    Normalizon shkronjat me thekse:
    ë -> e, ç -> c
    Dhe i kthen të gjitha në uppercase.
    """
    ch = unicodedata.normalize("NFKD", ch)
    ch = "".join(c for c in ch if not unicodedata.combining(c))
    return ch.upper()


def pastro_tekstin(text):
    """
    Kthen vetëm shkronjat A-Z.
    Përdoret për analizë frekuencore dhe për çelësin.
    """
    rezultat = []
    for ch in text:
        nc = normalizo_shkronjen(ch)
        if nc in ALPHABET:
            rezultat.append(nc)
    return "".join(rezultat)


def _siguro_celesin(celesi):
    celesi_pastruar = pastro_tekstin(celesi)
    if not celesi_pastruar:
        raise ValueError("Çelësi nuk mund të jetë bosh.")
    return celesi_pastruar


def enkripto(text, celesi):
    """
    Enkriptim me Vigenère.
    Ruan hapësirat, presjet dhe simbolet e tjera.
    """
    celesi = _siguro_celesin(celesi)
    rezultati = []
    j = 0

    for ch in text:
        nc = normalizo_shkronjen(ch)
        if nc in ALPHABET:
            t = ALPHABET.index(nc)
            k = ALPHABET.index(celesi[j % len(celesi)])
            rezultati.append(ALPHABET[(t + k) % 26])
            j += 1
        else:
            rezultati.append(ch)

    return "".join(rezultati)


def dekripto(text, celesi):
    """
    Dekriptim me Vigenère.
    Ruan hapësirat, presjet dhe simbolet e tjera.
    """
    celesi = _siguro_celesin(celesi)
    rezultati = []
    j = 0

    for ch in text:
        nc = normalizo_shkronjen(ch)
        if nc in ALPHABET:
            t = ALPHABET.index(nc)
            k = ALPHABET.index(celesi[j % len(celesi)])
            rezultati.append(ALPHABET[(t - k) % 26])
            j += 1
        else:
            rezultati.append(ch)

    return "".join(rezultati)


def gjenero_celes_te_rastesishem(gjatesia):
    """
    Gjeneron një çelës random me gjatësi të dhënë.
    """
    if gjatesia <= 0:
        raise ValueError("Gjatësia e çelësit duhet të jetë pozitive.")
    return "".join(random.choice(ALPHABET) for _ in range(gjatesia))