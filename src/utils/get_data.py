import requests

# Spécifie l'URL du fichier à télécharger
file_url = "https://www.data.gouv.fr/fr/datasets/r/6a4ba569-740e-43cf-a8fc-63e4ce7fb61b"

# Spécifie le chemin où enregistrer le fichier
output_file_path = "data\\raw\\raw_data.csv"

# Faire une requête HTTP pour télécharger le fichier
response = requests.get(file_url)

# Vérifie que la requête a réussi (code 200)
if response.status_code == 200:
    # Ouvri le fichier en mode écriture binaire pour sauvegarder le contenu
    with open(output_file_path, 'wb') as file:
        file.write(response.content)  # Écrit le contenu téléchargé dans le fichier

    print(f"Fichier téléchargé et enregistré à : {output_file_path}")
else:
    print(f"Erreur lors du téléchargement du fichier : {response.status_code}")
