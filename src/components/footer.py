# Import
from dash import html, dcc

# Création du Footer
def Footer():
    return html.Footer(
        children=[
            html.P('© Dashboard créé par : Vladislav SENECHAL & Baptiste RIBEYROL, 2024'),
        ], style={'textAlign': 'center', 'backgroundColor': '#FFFFFF'}
    )