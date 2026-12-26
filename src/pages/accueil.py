from dash import html

from src.data import SOURCES, YEARS, departments, number, totals

layout = html.Section([
    html.H2("Que produit-on sur le réseau d’Enedis ?"),
    html.P("Explorez les volumes d’électricité enregistrés de 2011 à 2023 "
           "dans les communes du jeu de données. Le périmètre couvre une partie "
           "de la production française.", className="intro"),
    html.Div([
        html.Div([html.Strong(number(value)), html.Span(label)])
        for value, label in [
            (len(totals), "observations"), (len(YEARS), "années"),
            (len(SOURCES), "filières"), (departments.index.levels[1].size, "départements"),
        ]
    ], className="stats"),
    html.H3("Explorer les données"),
    html.Dl([
        html.Dt("Filières"), html.Dd("Suivre l’évolution annuelle d’une source d’énergie."),
        html.Dt("Régions"), html.Dd("Comparer les parts régionales pour une année donnée."),
        html.Dt("Départements"), html.Dd("Localiser la production par filière sur une carte."),
        html.Dt("Distribution"), html.Dd("Examiner les volumes par commune, année et domaine de tension."),
    ]),
    html.P(["Source · ", html.A("Enedis, production annuelle par filière à la maille commune",
            href="https://www.data.gouv.fr/fr/datasets/production-electrique-annuelle-par-filiere-a-la-maille-commune/",
            target="_blank", rel="noopener noreferrer"),
            ". Export historique filtré pour ce projet universitaire."], className="note"),
])
