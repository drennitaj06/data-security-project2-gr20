import os
from collections import Counter

ALBANIAN_FREQUENCIES = {
    'E': 0.203, 'I': 0.074, 'A': 0.071, 'T': 0.068,
    'N': 0.060, 'R': 0.057, 'S': 0.052, 'H': 0.048, 'L': 0.042,
    'M': 0.041, 'U': 0.038, 'K': 0.031, 'O': 0.029, 'D': 0.028,
    'J': 0.027, 'P': 0.021, 'G': 0.016, 'V': 0.014, 'B': 0.013,
    'F': 0.011, 'Q': 0.010, 'C': 0.008, 'Y': 0.006, 'Z': 0.006,
    'X': 0.001
}
def split_ciphertext(ciphertext, key_length):
    groups = [""] * key_length
    for i, char in enumerate(ciphertext):
        groups[i % key_length] += char
    return groups