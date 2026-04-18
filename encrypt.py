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

if __name__ == "__main__":
    main()