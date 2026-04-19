from utils import lexo_file, shkruaj_file
from vigenere import enkripto, gjenero_celes_te_rastesishem


def main():
    print("Enkriptim me Vigenère")
    print("\nZgjedh mënyrën e futjes së plaintext-it:")
    print("1) Shkruaje direkt")
    print("2) Lexoje nga file")

    zgjedhja = input("Zgjedhja jote: ").strip()

    if zgjedhja == "1":
        print("\nShkruaj plaintext-in. Mbaro me një rresht bosh:")
        rreshta = []
        while True:
            line = input()
            if line == "":
                break
            rreshta.append(line)
        plaintext = "\n".join(rreshta)

    elif zgjedhja == "2":
        path = input("Shkruaj path-in e file-it: ").strip()
        plaintext = lexo_file(path)
    else:
        print(" Zgjedhje e pavlefshme.")
        return

    if not plaintext.strip():
        print(" Plaintext-i është bosh.")
        return
    
    
    
    print("\nZgjedh mënyrën e çelësit:")
    print("1) Shkruaje çelësin manualisht")
    print("2) Gjenero çelës random me gjatësi të caktuar")

    key_mode = input("Zgjedhja jote: ").strip()

    if key_mode == "1":
        key = input("Shkruaj çelësin: ").strip()
        if not key:
            print("Çelësi nuk mund të jetë bosh.")
            return

    elif key_mode == "2":
        try:
            length = int(input("Shkruaj gjatësinë e çelësit: ").strip())
            if length <= 0:
                raise ValueError
        except ValueError:
            print("Jep një numër të vlefshëm pozitiv.")
            return
        key = gjenero_celes_te_rastesishem(length)
        print("Çelësi i gjeneruar është:", key)

    else:
        print("Zgjedhje e pavlefshme.")
        return
    
    ciphertext = enkripto(plaintext, key)

    shkruaj_file("data/ciphertext.txt", ciphertext)
    print("\nCiphertext-i u ruajt në data/ciphertext.txt")
    print("\nCiphertext:")
    print(ciphertext)
    
if __name__ == "__main__":
    main()