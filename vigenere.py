import os
from collections import Counter

# 1. Përcakto frekuencat e gjuhës shqipe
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
        group_index = i % key_length
        groups[group_index] += char
    return groups

def calculate_chi_square(text_block, shift):
    chi_square = 0.0
    length = len(text_block)

    if length == 0:
        return float('inf')

    shifted_block = []
    for char in text_block:
        base = ord('A')
        new_code = (ord(char) - base - shift) % 26
        shifted_block.append(chr(new_code + base))

    observed_freq = Counter(shifted_block)

    for char, propability in ALBANIAN_FREQUENCIES.items():
        if char not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            continue

        E = propability * length
        O = observed_freq.get(char, 0)

        if E > 0:
            chi_square += ((O - E) ** 2) / E

    return chi_square

def find_best_shift(text_block):
    lowest_chi_square = float('inf')
    best_shift = 0

    for shift in range(26):
        calculated_chi_square = calculate_chi_square(text_block, shift)

        if calculated_chi_square < lowest_chi_square:
            lowest_chi_square = calculated_chi_square
            best_shift = shift

    return best_shift

def crack_vigenere(ciphertext, key_length):
    blocks = split_ciphertext(ciphertext, key_length)
    key = ""

    for block in blocks:
        best_shift = find_best_shift(block)

        key_char = chr(best_shift + ord('A'))
        key += key_char

    return key

def encrypt_vigenere(plaintext, key):
    ciphertext = ""
    key_length = len(key)
    for i, char in enumerate(plaintext.upper()):
        if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            base = ord('A')
            p_val = ord(char) - base
            k_val = ord(key[i % key_length]) - base
            c_val = (p_val + k_val) % 26
            ciphertext += chr(c_val + base)
    return ciphertext

def read_cryptography(filename):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(script_dir, filename)

    print(f"\n[DEBUG] Python po e kërkon skedarin fiks këtu: {full_path}\n")

    try:
        with open(full_path, 'r', encoding='utf-8-sig') as file:
            full_text = file.read().upper()
        full_text = full_text.replace('Ë', 'E').replace('Ç', 'C')
        cryptographic_text = "".join(letter for letter in full_text if letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        return cryptographic_text

    except FileNotFoundError:
        print(f"[-] GABIM KRYESOR: Skedari NUK u gjet në kompjuterin tënd!")
        return ""

# === TESTIMI I SAKTË I SKRIPTIT ===
if __name__ == "__main__":
    # 1. Marrim një tekst shqip të mjaftueshëm për analizë statistikore (mbi 80 shkronja)
    teksti_origjinal = read_cryptography('lahuta_e_malcis')
    celesi_sekret = "FIEK"

    # 2. E kriptojmë saktë matematikisht
    teksti_shifruar = encrypt_vigenere(teksti_origjinal, celesi_sekret)

    # 3. E fusim në skriptin tënd (cracker)
    gjatesia_e_ditur = len(celesi_sekret)
    celes_i_gjetur = crack_vigenere(teksti_shifruar, gjatesia_e_ditur)

    print("\n--- REZULTATET E TESTIMIT ---")
    print(f"[*] Teksti Origjinal ({len(teksti_origjinal)} shkronja): {teksti_origjinal}")
    print(f"[*] Teksti i Shifruar: {teksti_shifruar}")
    print(f"[*] Çelësi i gjetur nga algoritmi Chi-Square: {celes_i_gjetur}")

    if celes_i_gjetur == celesi_sekret:
        print("[+] SUKSES! Analiza e frekuencave e theu shifrën Vigenère.")
    else:
        print("[-] Dështim. (Ndoshta teksti është ende shumë i shkurtër).")