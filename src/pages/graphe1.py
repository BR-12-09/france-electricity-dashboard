# Imports
import pandas as pd
import plotly.express as px
from dash import dcc, html, Output, Input, callback

# Lecture du fichier cleaned_data.csv
df = pd.read_csv("data\\cleaned\\cleaned_data.csv", sep=",")

# Filière par défaut pour la création du graphique par défaut
filière_par_défaut = 'Energie produite annuelle Photovoltaïque Enedis (MWh)'
# Créer des dictionnaire pour facilement faire le lien entre les colonnes du fichier et les mots qu'on veut employer sur le dashboard
filières_dict_dropdown = {
    'Energie produite annuelle Photovoltaïque Enedis (MWh)':'Photovoltaïque',
    'Energie produite annuelle Eolien Enedis (MWh)':'Éolienne',
    'Energie produite annuelle Hydraulique Enedis (MWh)':'Hydraulique',
    'Energie produite annuelle Bio Energie Enedis (MWh)':'Bio énergie',
    'Energie produite annuelle Cogénération Enedis (MWh)':'Cogénération',
    'Energie produite annuelle Autres filières Enedis (MWh)':'Autres filières',
}
filières_dict_title_text = {
    'Energie produite annuelle Photovoltaïque Enedis (MWh)':'photovoltaïque',
    'Energie produite annuelle Eolien Enedis (MWh)':'éolienne',
    'Energie produite annuelle Hydraulique Enedis (MWh)':'hydraulique',
    'Energie produite annuelle Bio Energie Enedis (MWh)':'biologique',
    'Energie produite annuelle Cogénération Enedis (MWh)':'de cogénération',
    'Energie produite annuelle Autres filières Enedis (MWh)':'d\'autres filières',
}
filières_dict_description2_text = {
    'Energie produite annuelle Photovoltaïque Enedis (MWh)':'On remarque sur ce graphique que la production ne fait que croître au fil des années, d\'autant plus à partir de 2020. En 2011 la production était de 1.37 millions de MWh contre 18 millions de MWh en 2023, elle a donc été multipliée par 13.',
    'Energie produite annuelle Eolien Enedis (MWh)':'On remarque sur ce graphique que la production ne fait que croître au fil des années, même si il y a une baisse de production en 2021 et 2022. En 2011 la production était de 9.96 millions de MWh contre 40.8 millions de MWh en 2023, elle a donc été multipliée par 4.',
    'Energie produite annuelle Hydraulique Enedis (MWh)':'On remarque sur ce graphique que la production ne fait que croître puis décroître au fil des années. En 2011 la production était de 3 millions de MWh contre 4.76 millions de MWh en 2023 avec un pic en 2020 enregistrant 4.97 Millions de MWh, elle a donc un peu augmentée.',
    'Energie produite annuelle Bio Energie Enedis (MWh)':'On remarque sur ce graphique que la production ne fait que croître au fil des années, sauf en 2023 où il y a une légère baisse. En 2011 la production était de 3 millions de MWh contre 5.97 millions de MWh en 2023 avec un pic en 2022 enregistrant 6.26 Millions de MWh, elle a donc à peine doublée.',
    'Energie produite annuelle Cogénération Enedis (MWh)':'On remarque sur ce graphique que la production n\'a fait que diminuer de 2011 à 2014, mais après cette année elle a réaugmentée. En 2011 la production était de 5.24 millions de MWh contre 5.68 millions de MWh en 2023 avec un pic en 2022 enregistrant 6.20 Millions de MWh, elle a donc à peine augmentée.',
    'Energie produite annuelle Autres filières Enedis (MWh)':'On remarque sur ce graphique que la production a stagnée de 2011 à 2019, puis a largement augmentée après 2019 et jusqu\'en 2023. En 2011 la production était de 30 milles MWh contre 636.06 milles MWh en 2023, elle a donc été multipliée par 21.',
}

# Création du graphique
# Calcul de la somme des valeurs présentes dans la colonne filière_par_défaut des data groupées par années
data = df.groupby('Année')[filière_par_défaut].sum().reset_index()
# Création du graphique en bar
fig = px.line(data, x='Année', y=filière_par_défaut, markers=True, color_discrete_sequence=['#696969'])
# Modification du template des infobulles pour changer le design des textes affichés
fig.update_traces(hovertemplate='Énergie produite = %{y} de MWh')
# Modification du layout du graphique pour mettre toutes les années et pas une année sur deux
fig.update_layout(xaxis=dict(tickmode='array',tickvals=data['Année'],ticktext=data['Année']))

# Retourne le layout
layout = html.Div([
    # Ajouter un Header pour le titre
    html.H1(id='title-graphique1', children=f'Évolution de la production d\'énergie {filières_dict_title_text[filière_par_défaut]} par année en France chez Enedis', style={'textAlign': 'center', 'color': '#000000'}),
    html.Div([
        html.Div([
            # Ajout d'un Dropdown pour choisir la filière
            html.Div([
                html.U(html.Label('Filière :', style={'textAlign': 'center', 'color': '#000000'}))
            ]),
            html.Br(),
            html.Div([
                dcc.Dropdown(id='filières-dropdown-graphique1', options=[{'label': filières_dict_dropdown[y], 'value': y} for y in filières_dict_dropdown.keys()], value=filière_par_défaut,clearable=False, style={'textAlign': 'center', 'width': 'auto', 'minWidth': '200px'})
            ], style={'display': 'flex', 'justifyContent': 'center'}),
            # Ajout du graphique
            dcc.Graph(id='graphique1', figure=fig, style={'height':'430px'})
        ], style={'flex': '2'}),
        html.Div([
            # Ajout d'une description du graphique
            html.Div([
                html.U(html.Label('Description :', style={'textAlign': 'center', 'color': '#000000'}))
            ]),
            html.Br(),
            html.Div(id='description1-graphique1', children=f'Ce graphique montre l\'évolution de la production d\'énergie {filières_dict_title_text[filière_par_défaut]} en fonction des années en France de 2011 à 2023 chez Enedis.', style={'marginLeft':'10px', 'marginRight':'10px'}),
            html.Br(),
            html.Div(id='description2-graphique1', children=[html.Span(filières_dict_description2_text[filière_par_défaut].split(". ")[0]+'.'),html.Br(),html.Span(". ".join(filières_dict_description2_text[filière_par_défaut].split(". ")[1:]))], style={'marginLeft':'10px', 'marginRight':'10px'})
        ], style={'flex': '1', 'borderLeft': '1px solid #ccc', 'textAlign': 'center', 'color': '#000000'})
    ], style={'display': 'flex', 'height' : '500px'})
])

# Définition du décorateur faisant le lien entre les composants à lire et modifier
@callback(
    # Les Outputs sont les composants à modifier
    [Output('title-graphique1', 'children'), Output('graphique1', 'figure'), Output('description1-graphique1', 'children'), Output('description2-graphique1', 'children')],
    # Les Inputs sont les composant à lire
    [Input('filières-dropdown-graphique1', 'value')]
)
# Création de la fonction d'update du deuxième graphique
def update_graph(selected_filière):

    # Update du graphique
    data = df.groupby('Année')[selected_filière].sum().reset_index()
    fig = px.line(data, x='Année', y=selected_filière, markers=True, color_discrete_sequence=['#696969'])
    fig.update_traces(hovertemplate='Énergie produite = %{y} de MWh')
    fig.update_layout(xaxis=dict(tickmode='array',tickvals=data['Année'],ticktext=data['Année']))

    # Update du titre du graphique
    title = f'Évolution de la production d\'énergie {filières_dict_title_text[selected_filière]} par année en France chez Enedis'
    
    # Update de la description du graphique
    description = f'Ce graphique montre l\'évolution de la production d\'énergie {filières_dict_title_text[selected_filière]} en fonction des années en France de 2011 à 2023 chez Enedis.'
    description2 = filières_dict_description2_text[selected_filière]
    description2 = [
        html.Span(filières_dict_description2_text[selected_filière].split(". ")[0]+'.'),
        html.Br(),
        html.Span(". ".join(filières_dict_description2_text[selected_filière].split(". ")[1:]))
    ]
    return title, fig, description, description2