"""Retire de mots.md les mots listés dans une issue « Mots bannis » envoyée par l'app Générateur de mot.

Le texte de l'issue vient de n'importe qui : seuls les mots qui existent déjà dans mots.md sont repris.
Usage : ISSUE_BODY="- mot" python3 mots_bannis.py mots.md description.md
Affiche le nombre de mots retirés.
"""
import os
import sys
import unicodedata


def requested(body):
    """Mots des lignes « - mot »."""
    lines = unicodedata.normalize("NFC", body).splitlines()
    return {line[2:].strip() for line in lines if line.startswith("- ")} - {""}


def remove(text, words):
    """Renvoie le fichier sans les lignes de ces mots, et la liste des mots retirés."""
    kept, removed, in_table = [], [], False
    for line in text.splitlines(keepends=True):
        if in_table and line.startswith("| "):
            word = line.split("|")[1].strip()
            if word in words:
                removed.append(word)
                continue
        elif line.startswith("|---"):
            in_table = True
        kept.append(line)
    return "".join(kept), removed


def main():
    path, description = sys.argv[1:3]
    words = requested(os.environ.get("ISSUE_BODY", ""))
    with open(path, encoding="utf-8", newline="") as file:
        text = file.read()
    result, removed = remove(text, words)
    if removed:
        with open(path, "w", encoding="utf-8", newline="") as file:
            file.write(result)
        with open(description, "w", encoding="utf-8") as file:
            file.write("Supprimer ces mots : ils ne sont pas considérés comme de bons mots pour le dictionnaire.\n\n")
            file.writelines(f"- {word}\n" for word in removed)
            missing = len(words) - len(removed)
            if missing:
                file.write(f"\n{missing} autre(s) mot(s) demandé(s), absent(s) du dictionnaire.\n")
            file.write(f"\nCloses #{int(os.environ['ISSUE_NUMBER'])}\n")
    print(len(removed))


if __name__ == "__main__":
    main()
