# Imports
from dash import html, dcc

from src.pages import accueil, graphe1, graphe2, maps, histogramme

# Création du Navbar
def Navbar():
    return html.Nav(
        children=[
            dcc.Tabs([
                dcc.Tab(label='Accueil', children=[accueil.layout]),
                dcc.Tab(label='Graphique 1', children=[graphe1.layout]),
                dcc.Tab(label='Graphique 2', children=[graphe2.layout]),
                dcc.Tab(label='Cartes', children=[maps.layout]),
                dcc.Tab(label='Histogramme', children=[histogramme.layout])
            ]),
        ], style={'textAlign': 'center', 'backgroundColor': '#FFFFFF'}
    )
