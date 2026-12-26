# Imports
import pandas as pd
import plotly.express as px
from dash import dcc, html, Output, Input, callback, ctx, no_update

# Lecture du fichier cleaned_data.csv
df = pd.read_csv("data\\cleaned\\cleaned_data.csv", sep=",")

# Les années doivent être uniques
Années = df["Année"].unique()
# Création d'un dictionnaire dont les clés sont les années et les valeurs sont les données de l’année concernée
data = {Année: df.query("Année == @Année") for Année in Années}
# Année par défaut pour la création du graphique par défaut
année_par_défaut = 2011
# Création d'une liste pour facilement passer de filière en filière
filières_dict_dropdown = [
    'Energie produite annuelle Photovoltaïque Enedis (MWh)',
    'Energie produite annuelle Eolien Enedis (MWh)',
    'Energie produite annuelle Hydraulique Enedis (MWh)',
    'Energie produite annuelle Bio Energie Enedis (MWh)',
    'Energie produite annuelle Cogénération Enedis (MWh)',
    'Energie produite annuelle Autres filières Enedis (MWh)',
]
# Créer un dictionnaire pour facilement faire le lien entre les colonnes du fichier et les mots qu'on veut employer sur le dashboard
années_dict_description2_text = 'On remarque sur ce graphique que toutes les années, la moitié de l\'énergie produite totale est dû au trio régionale composés des Hauts de France, du Grand Est et de l\'Occitanie. Ensuite chacune avec entre 10% et 6% de la production totale d\'énergie viennent l\'Auvergne Rhone Alpes, la Nouvelle Aquitaine, la Bretagne, le Pays de la Loire et le Centre Val de Loire. Chaque année les dernières places appartiennet à la Provence Alpes Cote d\'Azur, la Bourgogne Franche Comte, la Normandie et enfin l\'Ile de France qui n\'a fait que perdre des positions de 2011 à 2023.'
# Création d'un dictionnaire pour associer les couleurs aux régions
couleurs_régions = {
    "Ile de France": "#332288",
    "Auvergne Rhone Alpes": "#117733",
    "Nouvelle Aquitaine": "#999933",
    "Occitanie": "#DDCC77",
    "Provence Alpes Cote d'Azur": "#661100",
    "Provence Alpes Cote D Azur": "#661100",
    "Grand Est": "#88CCEE",
    "Bretagne": "#AA4499",
    "Normandie": "#888888",
    "Hauts de France": "#CC6677",
    "Bourgogne Franche Comté": "#E1F2FB",
    "Centre Val de Loire": "#44AA99",
    "Pays de la Loire": "#882255",
}

# Création du graphique
# Calcule de la somme de l'énergie produite par les différentes filières
valeurs_totales = data[année_par_défaut][filières_dict_dropdown].sum(axis=1)
# Création du graphique en pie
fig = px.pie(data[année_par_défaut], values=valeurs_totales, names="Nom région", color="Nom région", color_discrete_map=couleurs_régions)
# Modification du template des infobulles pour changer le design des textes affichés
fig.update_traces(hovertemplate="Région : %{label}<br>Énergie produite totale = %{value} de MWh<br>")

# Retourne le layout
layout = html.Div([
    # Ajouter un Header pour le titre
    html.H1(id='title-graphique2', children=f'Évolution de l\'énergie produite totale en {année_par_défaut} par région de France chez Enedis', style={'textAlign': 'center', 'color': '#000000'}),
    html.Div([
        html.Div([
            # Ajout d'un Dropdown pour choisir l'année
            html.Div([
                html.U(html.Label('Année :', style={'textAlign': 'center', 'color': '#000000'}))
            ]),
            html.Br(),
            html.Div([
                dcc.Slider(id='année-slider-graphique2', min=min(Années), max=max(Années), value=année_par_défaut, marks={str(year): str(year) for year in Années}, step=1, tooltip={"always_visible": True, "placement": "bottom"}),
            ]),
            # Ajout du graphique
            dcc.Graph(id='graphique2', figure=fig, style={'height':'420px'}),
        ], style={'flex': '2'}),
        html.Div([
            # Ajout d'une description du graphique
            html.Div([
                html.U(html.Label('Description :', style={'textAlign': 'center', 'color': '#000000'}))
            ]),
            html.Br(),
            html.Div(id='description1-graphique2', children= f"Ce graphique montre l'évolution de l\'énergie produite totale en {année_par_défaut} en fonction des régions de France chez Enedis.", style={'marginLeft':'10px', 'marginRight':'10px'}),
            html.Br(),
            html.Div(id='description2-graphique2', children=[html.Span(années_dict_description2_text.split(". ")[0]+'.'),html.Br(),html.Span(". ".join(années_dict_description2_text.split(". ")[1:]))], style={'marginLeft':'10px', 'marginRight':'10px'})
        ], style={'flex': '1', 'borderLeft': '1px solid #ccc', 'textAlign': 'center', 'color': '#000000'})
    ], style={'display': 'flex', 'height' : '500px'}),
])

# Définition du décorateur faisant le lien entre les composants à lire et modifier
@callback(
    # Les Outputs sont les composants à modifier
    [Output('title-graphique2', 'children'), Output('graphique2', 'figure'), Output('description1-graphique2', 'children'), Output('description2-graphique2', 'children')],
    # Les Inputs sont les composant à lire
    [Input('année-slider-graphique2', 'value')]
)

# Création de la fonction d'update du deuxième graphique
def update_graph(selected_year):

    # Update du graphique
    valeurs_totales = data[selected_year][filières_dict_dropdown].sum(axis=1)
    fig = px.pie(data[selected_year], values=valeurs_totales, names="Nom région", color="Nom région", color_discrete_map=couleurs_régions)
    fig.update_traces(hovertemplate="Région : %{label}<br>Énergie produite totale = %{value} de MWh<br>")

    # Update du titre du graphique
    title = f"Évolution de l\'énergie produite totale en {selected_year} par région de France chez Enedis"
    
    # Update de la description du graphique
    description = f"Ce graphique montre l'évolution de l\'énergie produite totale en {selected_year} en fonction des régions de France chez Enedis."
    description2 = années_dict_description2_text
    return title, fig, description, description2