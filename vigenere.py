# 1. Përcakto frekuencat e gjuhës shqipe (shembull i përafërt për A-Z)
ALBANIAN_FREQUENCIES = {
    'Ë': 0.105, 'E': 0.098, 'I': 0.074, 'A': 0.071, 'T': 0.068,
    'N': 0.060, 'R': 0.057, 'S': 0.052, 'H': 0.048, 'L': 0.042,
    'M': 0.041, 'U': 0.038, 'K': 0.031, 'O': 0.029, 'D': 0.028,
    'J': 0.027, 'P': 0.021, 'G': 0.016, 'V': 0.014, 'B': 0.013,
    'F': 0.011, 'Q': 0.010, 'Y': 0.006, 'Z': 0.006, 'C': 0.004,
    'Ç': 0.004, 'X': 0.001
}


def split_ciphertext(ciphertext, key_length):
    groups = [""] * key_length
    for i, char in enumerate(ciphertext):
        group_index = i % key_length
        groups[group_index] += char
    return groups


def calculate_chi_square(text_block, shift):
    # Zhvendos bllokun e tekstit me 'shift' (0-25)
    # Llogarit frekuencën e shkronjave në këtë bllok
    # Krahasoje me ALBANIAN_FREQUENCIES dhe kthe vlerën Chi-Square
    pass


def find_best_shift(text_block):
    # Për loop nga 0 në 25:
    # Llogarit Chi-Square për secilin shift
    # Kthe shift-in që ka vlerën më të vogël (më të afërt me shqipen)
    pass


def crack_vigenere(ciphertext, key_length):
    blocks = split_ciphertext(ciphertext, key_length)
    key = ""

    for block in blocks:
        best_shift = find_best_shift(block)
        # Kthe numrin e shift-it në shkronjë dhe shtoje te 'key'

    return key