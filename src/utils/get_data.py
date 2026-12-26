"""Téléchargement facultatif de l'export utilisé pour le projet de 2024."""

import hashlib
from pathlib import Path

import requests

URL = "https://git.esiee.fr/senechav/myproject/-/raw/main/data/raw/raw_data.csv"
SHA256 = "69365529cb4e0a30d45c4e2a493ccb231630787c3605fb4d3ed6b643409487cd"
RAW = Path(__file__).resolve().parents[2] / "data" / "raw" / "raw_data.csv"


def download():
    RAW.parent.mkdir(parents=True, exist_ok=True)
    partial = RAW.with_suffix(".part")
    digest = hashlib.sha256()
    try:
        with requests.get(URL, stream=True, timeout=(15, 120)) as response:
            response.raise_for_status()
            with partial.open("wb") as stream:
                for block in response.iter_content(chunk_size=1024 * 1024):
                    digest.update(block)
                    stream.write(block)
        if digest.hexdigest() != SHA256:
            raise ValueError("Le fichier reçu diffère de l’export 2024 attendu.")
        partial.replace(RAW)
    finally:
        partial.unlink(missing_ok=True)
    print(f"Export enregistré dans {RAW}")


if __name__ == "__main__":
    download()
