from utils import lexo_file, shkruaj_file
from vigenere import dekripto, pastro_tekstin
from frekuenca import nderto_modelin_frekuencor
from analiza import gjej_celesin


def main():

    print("Duke filluar sulmin ndaj Vigenère cipher (shqip)...")
    ciphertext_raw = lexo_file("data/ciphertext.txt")
    corpus_raw = lexo_file("data/korpus_shqip.txt")

    if not ciphertext_raw.strip():
        print("data/ciphertext.txt është bosh.")
        return

    if not corpus_raw.strip():
        print("data/korpus_shqip.txt është bosh.")
        return

    ciphertext_clean = pastro_tekstin(ciphertext_raw)
    if not ciphertext_clean:
        print("Ciphertext-i nuk ka shkronja të vlefshme.")
        return

    print("\n Teksti i enkriptuar u lexua dhe u pastrua me sukses!")
    
    
    try:
        gjatesia_celesit = int(input("\n Shkruaj gjatësinë e çelësit: ").strip())
        if gjatesia_celesit <= 0:
            raise ValueError
    except ValueError:
        print(" Jep një numër të vlefshëm pozitiv.")
        return

    if gjatesia_celesit > len(ciphertext_clean):
        print(" Gjatësia e çelësit është më e madhe se teksti.")
        return

    modeli = nderto_modelin_frekuencor(corpus_raw, smoothing=1.0)
    
    celesi = gjej_celesin(ciphertext_clean, gjatesia_celesit, modeli, top_n=3)
    print("\n Çelësi i gjetur është:", celesi)

    plaintext = dekripto(ciphertext_raw, celesi)

    print("\n Teksti i dekriptuar:")
    print(plaintext)

    shkruaj_file("results/decrypted.txt", plaintext)
    print("\n Rezultati u ruajt në results/decrypted.txt")
    print(" Sulmi përfundoi me sukses!")
    

    print(" Duke filluar sulmin ndaj Vigenère cipher (shqip)...")



if __name__ == "__main__":
    main()