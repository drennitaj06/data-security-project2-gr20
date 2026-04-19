from pathlib import Path


def lexo_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def shkruaj_file(path, content):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as f:
        f.write(content)