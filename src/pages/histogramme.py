# Imports
import pandas as pd
import plotly.express as px
from dash import dcc, html, Output, Input, callback

# Lecture du fichier cleaned_data.csv
df = pd.read_csv("data\\cleaned\\cleaned_data.csv", sep=",")

# Filière par défaut pour la création du graphique par défaut
filière_par_défaut = 'Energie produite annuelle Photovoltaïque Enedis (MWh)'
# Créer des dictionnaire pour facilement faire le lien entre les colonnes du fichier et les mots qu'on veut employer sur le dashboard
filières_dict_dropdown = [
    'Energie produite annuelle Photovoltaïque Enedis (MWh)',
    'Energie produite annuelle Eolien Enedis (MWh)',
    'Energie produite annuelle Hydraulique Enedis (MWh)',
    'Energie produite annuelle Bio Energie Enedis (MWh)',
    'Energie produite annuelle Cogénération Enedis (MWh)',
    'Energie produite annuelle Autres filières Enedis (MWh)',
]
description2_text = 'On remarque sur cet histogramme que en général plus l\'énergie produite augmente plus le nombre de sites diminue. On voit tout de même que la grande majoritée des sites produisent entre 0 et 500 MWh, c\'est pour cela que nous avons zoomer sur cette tranche pour mieux constater les données. Sur l\'histogramme zoomée on peut mieux remarquer que peu de sites produisent de 0 à 25 MWh et de même de 200 à 500 MWh. La plupart des sites sont présents dans la tranche de 25 à 200 MWh.'

# Création des histogrammes
# Calcul de la somme des valeurs présentes dans la colonne filière_par_défaut des data groupées par années
valeurs_totales = df[filières_dict_dropdown].sum(axis=1)
# Création de l'histogramme 1
fig = px.histogram(df,x=valeurs_totales,range_x=(0,2000),labels={'x': 'Energie Produite (MWh)', 'y': 'Nombre de sites'}, nbins=20, color_discrete_sequence=['#696969'])
# Modification du template des infobulles pour changer le design des textes affichés
fig.update_traces(xbins=dict(start=0,end =20000, size=20),hovertemplate="Energie Produite (MWh) = %{x}<br>Nombre de sites = %{y} <br>")
# Création de l'histogramme 2
fig1 = px.histogram(df,x=valeurs_totales,range_x=(0,500),labels={'x': 'Energie Produite (MWh)', 'y': 'Nombre de sites'},nbins=20, color_discrete_sequence=['#696969'])
# Modification du template des infobulles pour changer le design des textes affichés
fig1.update_traces(xbins=dict(start=0,end =20000, size=5),hovertemplate="Energie Produite (MWh) = %{x}<br>Nombre de sites = %{y} <br>")

# Retourne le layout
layout = html.Div([
    # Ajouter un Header pour le titre
    html.H1(id='title-histogramme', children=f'Évolution du nombre de sites produisant une certaine quantitée d\'énergie en MWh en France chez Enedis', style={'textAlign': 'center', 'color': '#000000'}),
    html.Div([
        html.Div([
            # Ajout d'un titre au premier histogramme
            html.H3('Total du nombre de sites produisant une quantité d\'énergie (allant de 20 en 20 MWh).', style={'textAlign': 'center', 'color': '#000000'}),
            # Ajout de l'histogramme 1
            dcc.Graph(id='histogramme1', figure=fig, style={'height':'430px'}),
            # Ajout d'un titre au deuxième histogramme
            html.H3('Zoom sur l\'histogramme en prenant l\'énergie produite de 0 à 500 MWh (allant de 5 en 5 MWh)', style={'textAlign': 'center', 'color': '#000000'}),
            # Ajout de l'histogramme 2
            dcc.Graph(id='histogramme2', figure=fig1, style={'height':'430px'})
        ], style={'flex': '2'}),
        html.Div([
            # Ajout d'une description des histogrammes
            html.Div([
                html.U(html.Label('Description :', style={'textAlign': 'center', 'color': '#000000'}))
            ]),
            html.Br(),
            html.Div(id='description1-histogramme', children=f'Cet histogramme montre la répartition du nombre de sites produisant une certaine quantitée d\'énergie en MWh en France chez Enedis.', style={'marginLeft':'10px', 'marginRight':'10px'}),
            html.Br(),
            html.Div(id='description2-histogramme', children=[html.Span(description2_text.split(". ")[0]+'.'),html.Br(),html.Span(". ".join(description2_text.split(". ")[1:]))], style={'marginLeft':'10px', 'marginRight':'10px'})
        ], style={'flex': '1', 'borderLeft': '1px solid #ccc', 'height':'960px', 'textAlign': 'center', 'color': '#000000'})
    ], style={'display': 'flex', 'height' : '500px', 'marginBottom':'460px'})
])

# Définition du décorateur faisant le lien entre les composants à lire et modifier
@callback(
    # Les Outputs sont les composants à modifier
    [Output('title-histogramme', 'children'), Output('histogramme1', 'figure'), Output('histogramme2', 'figure'), Output('description1-histogramme', 'children'), Output('description2-histogramme', 'children')],
    # Les Inputs sont les composant à lire
    [Input('filières-dropdown-histogramme', 'value')]
)
# Création de la fonction d'update du deuxième graphique
def update_graph():

    # Update du titre du graphique
    title = f'Évolution du nombre de sites produisant une certaine quantitée d\'énergie en MWh en France chez Enedis'
    
    # Update de la description du graphique
    description = f'Cet histogramme montre la répartition du nombre de sites produisant une certaine quantitée d\'énergie en MWh en France chez Enedis.'
    description2 = [
        html.Span(description2_text.split(". ")[0]+'.'),
        html.Br(),
        html.Span(". ".join(description2_text.split(". ")[1:]))
    ]
    return title, fig, fig1, description, description2