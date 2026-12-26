import pandas as pd
import unicodedata

# Charger le fichier CSV
df = pd.read_csv("data\\raw\\raw_data.csv", sep=";")
#print(df)#527 329 lignes * 25 colonnes

# Trier pour que la dataframe soit plus lisible
df_tri = df.sort_values(by=["Année", "Code département", "Code commune"])

# Fonction pour modifier la dataframe sans avoir de problème pour les tirets, mots de liaisons, accents, casses etc..
def lower_title(s):

    # Liste des mots de liaisons à laisser en minuscules
    liaison_en_minuscule = ['de', 'du', 'des', 'le', 'la', 'les', 'et', 'en', 'a', 'aux', 'au', 'sur']
    liaison_apostrophe_en_minuscule = ['d\'', 'l\'']
    # Liste des EPCI à laisser en majuscules
    EPCI_en_minuscule = ['cu', 'ca', 'cc', 'sa', 'me','bt','hta','kva']
    #exceptions = {"d azur": "d'Azur","D AZUR": "d'Azur"}

    # Fonction pour enlever les accents sur les lettres
    def remove_accents(s):
        return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c))
    
    # Enlever les accents
    s = remove_accents(s)
    # Remplacer les tirets par des espaces et mettre tout en minuscules
    s = s.replace('-', ' ').lower()

    # Séparer le texte en mots
    mots = s.split()
    mots_formates = []

    # Gérer le premier mot
    if mots[0] in liaison_en_minuscule:
        mots_formates.append(mots[0].capitalize())
    elif mots[0] in EPCI_en_minuscule:
        mots_formates.append(mots[0].upper())
    elif mots[0][0:2] in liaison_apostrophe_en_minuscule:
            mots[0] = mots[0][0].upper()+mots[0][1]+mots[0][2].upper()+mots[0][3:]#316
            mots_formates.append(mots[0])
    else:
        mots_formates.append(mots[0].capitalize())
    
    # Gérer les autres mots
    for mot in mots[1:]:
        if mot in liaison_en_minuscule:
            mots_formates.append(mot)
        elif mot in EPCI_en_minuscule:
            mots_formates.append(mot.upper())
        elif mot[0:2] in liaison_apostrophe_en_minuscule:
            mot = mot[:2]+mot[2].upper()+mot[3:]
            mots_formates.append(mot)
        #elif mot in exceptions:
        #    mots_formates.append(exceptions[s])
        else:
            mots_formates.append(mot.capitalize())
    return ' '.join(mots_formates)

#print(df_tri["Nom département"].unique())
#print(df_tri["Nom département"].nunique())

# Appliquer la fonction sur la dataframe triée
df_tri = df_tri.applymap(lambda x: lower_title(x) if isinstance(x, str) else x)
#df_tri["Nom commune"] = df_tri["Nom commune"].apply(lower_title)
#df_tri["Nom EPCI"] = df_tri["Nom EPCI"].apply(lower_title)
#df_tri["Code EPCI"] = df_tri["Code EPCI"].apply(lower_title)
#df_tri["Type EPCI"] = df_tri["Type EPCI"].apply(lower_title)
#df_tri["Nom département"] = df_tri["Nom département"].apply(lower_title) # problème d'or et d'armor et d'oise
#df_tri["Nom région"] = df_tri["Nom région"].apply(lower_title) # problème d'azur

#print(df_tri["Nom département"].unique())
#print(df_tri["Nom département"].nunique())

# Lister les colonnes spécifique à vérifier pour supprimer les lignes avec Na
colonnes_a_verifier = [
    'Nb sites Photovoltaïque Enedis',
    'Nb sites Eolien Enedis',
    'Nb sites Hydraulique Enedis',
    'Nb sites Bio Energie Enedis',
    'Nb sites Cogénération Enedis',
    'Nb sites Autres filières Enedis',
    'centroid'
]

# Créer une copie pour éviter les problèmes lors de la conversion de type plus tard
df_filtre_all = df_tri.copy()

# Supprimer toutes les lignes avec Na dans les colonnes spécifiées
for colonne in colonnes_a_verifier:
    df_filtre_all = df_filtre_all.dropna(subset=[colonne])

# Supprimer toutes les lignes ou il y a ZZ dans Type EPCI
df_filtre_all = df_filtre_all[~df_filtre_all["Type EPCI"].str.contains('zz', case=False)]

# Supprimer la colonne Geo Shape qui ne nous sert pas
df_filtre_all = df_filtre_all.drop(columns=["Geo Shape"])
#print(df_filtre_all)#265 746 lignes * 24 colonnes

# Changer le type pour les colonnes spécifiques au nombre de sites (float64 to int64)
for colonne in colonnes_a_verifier:
    if colonne != 'centroid':
        df_filtre_all[colonne] = df_filtre_all[colonne].astype('int64')

# Checker si il reste des valeurs vides (Na) dans chaque colonnes
columns_with_nan = df_filtre_all.isna().any()
#print(columns_with_nan)

# Checker si toutes les colonnes ont le bon type
columns_type = df_filtre_all.dtypes
#print(columns_type)

# Spécifie le chemin où enregistrer le fichier
output_file_path = "data\\cleaned\\cleaned_data.csv"
# Sauvegarde le fichier CSV filtré
df_filtre_all.to_csv(output_file_path, index=False)
print(f"Fichier téléchargé et enregistré à : {output_file_path}")