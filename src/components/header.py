# Import
from dash import html

# Création du Header
def Header(title):
    return html.Header(
        children=[
            html.H1(title, style={'textAlign': 'center', 'color': '#000000'}),
        ]
    )