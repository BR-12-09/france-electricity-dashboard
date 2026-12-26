# Import
from dash import html, dcc

# Création de la page d'acceuil
layout =  html.Div([
    # Titre du dashboard
    html.H1('Production Électrique en France : Évolution par Filière et Région/Département (2011 - 2023)', style={'textAlign': 'center'}),
    # Sous-catégorie 1 de la page d'accueil du dashboard (Présentation du dashboard)
    html.H3('Présentation du dashboard', style={'textAlign': 'center'}),
    html.Div('Bienvenue sur ce dashboard interactif, qui explore l\'évolution de la production d\'électricité en France entre 2011 et 2023.', style={'textAlign': 'center'}),
    html.Div('En vous déplaçant dans les différentes sections, vous découvrirez les dynamiques de production des principales filières énergétiques (solaire, éolien, hydraulique, bio, cogénération et autres) et l\'évolution de cette production dans les différents départements français.', style={'textAlign': 'center'}),
    # Sous-catégorie 2 de la page d'accueil du dashboard (Données choisis pour créer le dashboard)
    html.H3('À propos des données', style={'textAlign': 'center'}),
    html.Div('Les données utilisées pour ce projet proviennent du site internet data.gouv.fr et ont été mises en ligne par l\'entreprise Enedis.', style={'textAlign': 'center'}),
    html.Div('Elles sont actualisées jusqu\'en 2023 et classées par filière énergétique et communes, permettant une analyse fine des évolutions annuelles.', style={'textAlign': 'center'}),
    html.Br(),
    html.Div(['Sources des données : ', dcc.Link('https://www.data.gouv.fr/fr/datasets/production-electrique-annuelle-par-filiere-a-la-maille-commune/', href='https://www.data.gouv.fr/fr/datasets/production-electrique-annuelle-par-filiere-a-la-maille-commune/')], style={'textAlign': 'center'}),
    # Sous-catégorie 3 de la page d'accueil du dashboard (Structure du dashboard)
    html.H3('Structure de dashboard', style={'textAlign': 'center'}),
    html.Div([
        html.Ul([
            html.Li('Page d\'accueil : Présentation du dashboard.'),
            html.Li([
                'Visualisations :',
                html.Ul([
                    html.Li('L\'évolution de la production d\'énergie par filière énergétique et par année en France.'),
                    html.Li('L\'évolution de la production totale d\'électricité par année et par région.'),
                    html.Li('L\'évolution des cartes de production d\'énergie par année et par filière énergétique.'),
                    html.Li('L\'évolution du nombre de sites produisant une certaine quantitée d\'énergie.')
                ], style={'listStylePosition': 'inside', 'paddingLeft': '20px'})
            ])
        ], style={'listStylePosition': 'inside', 'textAlign': 'left', 'display': 'inline-block'})
    ], style={'textAlign': 'center', 'marginBottom': '79px'})
])