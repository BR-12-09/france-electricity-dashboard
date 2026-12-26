"""Une seule lecture du fichier ESIEE et des agrégats communs aux quatre vues."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "cleaned" / "cleaned_data.csv"
GEOJSON = ROOT / "src" / "pages" / "departements.geojson"

LABELS = {
    "Photovoltaïque": "Photovoltaïque", "Eolien": "Éolien",
    "Hydraulique": "Hydraulique", "Bio Energie": "Bioénergies",
    "Cogénération": "Cogénération", "Autres filières": "Autres filières",
}
FIELDS = {f"Energie produite annuelle {key} Enedis (MWh)": name
          for key, name in LABELS.items()}
SOURCES = list(FIELDS.values())
REGIONS = {
    11: "Île-de-France", 24: "Centre-Val de Loire", 27: "Bourgogne-Franche-Comté",
    28: "Normandie", 32: "Hauts-de-France", 44: "Grand Est", 52: "Pays de la Loire",
    53: "Bretagne", 75: "Nouvelle-Aquitaine", 76: "Occitanie",
    84: "Auvergne-Rhône-Alpes", 93: "Provence-Alpes-Côte d’Azur",
}

df = pd.read_csv(CSV, usecols=["Année", "Code région", "Code département", *FIELDS],
                 dtype={"Code département": str}).rename(columns=FIELDS)
df["Code département"] = df["Code département"].str.zfill(2)
annual = df.groupby("Année")[SOURCES].sum()
YEARS = annual.index.tolist()
departments = df.groupby(["Année", "Code département"])[SOURCES].sum()
# Le libellé de la région 93 change dans le CSV. Le code reste stable.
regions = df.groupby(["Année", "Code région"])[SOURCES].sum().sum(axis=1)
totals = df[SOURCES].sum(axis=1)


def number(n, decimals=0):
    return f"{n:,.{decimals}f}".replace(",", " ").replace(".", ",")
