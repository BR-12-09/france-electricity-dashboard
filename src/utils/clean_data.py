"""Rejoue le nettoyage de 2024 dans data/raw sans modifier le CSV publié."""

import unicodedata
from functools import lru_cache
from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parents[2] / "data" / "raw"
LIAISONS = {"de", "du", "des", "le", "la", "les", "et", "en", "a", "aux", "au", "sur"}
SIGLES = {"cu", "ca", "cc", "sa", "me", "bt", "hta", "kva"}


@lru_cache(maxsize=50_000)
def lower_title(text):
    """Conserve les conventions de casse et d'accentuation du projet initial."""
    normalized = unicodedata.normalize("NFKD", text)
    words = "".join(c for c in normalized if not unicodedata.combining(c))
    result = []
    for i, word in enumerate(words.replace("-", " ").lower().split()):
        if i and word in LIAISONS:
            result.append(word)
        elif word in SIGLES:
            result.append(word.upper())
        elif word.startswith(("d'", "l'")):
            prefix = word[:2] if i else word[:2].capitalize()
            result.append(prefix + word[2:].capitalize())
        else:
            result.append(word.capitalize())
    return " ".join(result)


def clean(raw):
    counts = [c for c in raw if c.startswith("Nb sites ")]
    if len(counts) != 6:
        raise ValueError("Six colonnes de comptage de sites sont attendues.")
    data = raw.dropna(subset=counts + ["centroid"])
    data = data.loc[~data["Type EPCI"].str.contains("zz", case=False, na=False)].copy()
    for col in data.select_dtypes(include=["object", "string"]):
        data[col] = data[col].map(lower_title, na_action="ignore")
    data[counts] = data[counts].astype("int64")
    return data.sort_values(["Année", "Code département", "Code commune"])


if __name__ == "__main__":
    source = pd.read_csv(RAW_DIR / "raw_data.csv", sep=";", encoding="utf-8-sig",
                         usecols=lambda col: col != "Geo Shape", dtype={"Code EPCI": str})
    result = clean(source)
    target = RAW_DIR / "rebuilt_data.csv"
    result.to_csv(target, index=False)
    print(f"{len(source)} lignes en entrée, {len(result)} retenues dans {target}")
