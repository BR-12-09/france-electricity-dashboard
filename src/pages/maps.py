# Imports
import pandas as pd
import plotly.express as px
from dash import html, dcc, Output, Input, callback
import folium
import json

# Lecture du fichier cleaned_data.csv
df = pd.read_csv("data\\cleaned\\cleaned_data.csv", sep=",")

# Les années doivent être uniques
Années = df["Année"].unique()

# Créer une liste pour facilement passer de filière en filière
filières_dict_dropdown = {
    'Energie produite annuelle Photovoltaïque Enedis (MWh)':'Photovoltaïque',
    'Energie produite annuelle Eolien Enedis (MWh)':'Éolienne',
    'Energie produite annuelle Hydraulique Enedis (MWh)':'Hydraulique',
    'Energie produite annuelle Bio Energie Enedis (MWh)':'Bio énergie',
    'Energie produite annuelle Cogénération Enedis (MWh)':'Cogénération',
    'Energie produite annuelle Autres filières Enedis (MWh)':'Autres filières',
}
filières_dict_text = {
    'Energie produite annuelle Photovoltaïque Enedis (MWh)':'photovoltaïque',
    'Energie produite annuelle Eolien Enedis (MWh)':'éolienne',
    'Energie produite annuelle Hydraulique Enedis (MWh)':'hydraulique',
    'Energie produite annuelle Bio Energie Enedis (MWh)':'biologoque',
    'Energie produite annuelle Cogénération Enedis (MWh)':'cogénération',
    'Energie produite annuelle Autres filières Enedis (MWh)':'d\'autres filières',
}
filière_par_défaut = 'Energie produite annuelle Photovoltaïque Enedis (MWh)'
année_par_défaut = 2011

# Création d'une DataFrame résumée par année
def summarize_data(selected_filière):
    return df.groupby('Année')[selected_filière].sum().reset_index(name='Energie')

# Initialisation des données par défaut pour l'année par défaut
data = summarize_data(filière_par_défaut)

# Création de la map
coords = (46.603354, 1.888334)
folium_map = folium.Map(location=coords, tiles='OpenStreetMap', zoom_start=6)

# Créer la carte choroplèthe
folium.Choropleth(
    geo_data='src/pages/departements.geojson',
    name='choropleth',
    data=data,
    columns=['Année', 'Energie'],
    key_on='feature.properties.code',  # Assurez-vous que ce champ correspond
    fill_color='YlGn',
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name=f'{filière_par_défaut} (MWh)'
).add_to(folium_map)

# Retourne le layout
layout = html.Div([
    html.H1(id="title-map", children=f"Carte de la production d'énergie {filières_dict_text[filière_par_défaut]} en {année_par_défaut} en France chez Enedis", style={'textAlign': 'center'}),
    html.Div([
        html.Div([
            html.Div([
                html.U(html.Label('Année :', style={'textAlign': 'center', 'color': '#000000'})), 
                html.Br(),
                dcc.Dropdown(id="année-dropdown-map", options=[{'label': str(y), 'value': y} for y in Années],value=année_par_défaut,clearable=False, style={'textAlign': 'center', 'width': 'auto', 'minWidth': '200px'})
                ],style={'paddingRight': '100px'}),
            html.Div([
                html.U(html.Label('Filière', style={'textAlign': 'center', 'color': '#000000'})),
                html.Br(),
                dcc.Dropdown(id="filiere-dropdown-map", options=[{'label': filières_dict_dropdown[y], 'value': y} for y in filières_dict_dropdown.keys()],value=filière_par_défaut,clearable=False, style={'textAlign': 'center', 'width': 'auto', 'minWidth': '200px'})
                ]),
        ], style={'display': 'flex', 'flexDirection': 'row', 'alignItems': 'center', 'justifyContent': 'center', 'marginBottom': '10px'}),
        html.Div([html.Iframe(id='map-iframe', style={'height': '700px', 'width': '95%'})]),
    ]),
    html.Br(),
    html.Div([
        html.Div([
            html.U(html.Label('Description :', style={'textAlign': 'center', 'color': '#000000'})),
            html.Br(),
            html.Div(id='description1-map', children=f"Cette carte montre la production d'énergie {filières_dict_text[filière_par_défaut]} en {année_par_défaut} en fonction des départements de France chez Enedis.", style={'marginLeft': '10px', 'marginRight': '10px'}),
            html.Br(),])
    ], style={'height': '500px', 'marginBottom': '170px'})
])

# Définition du décorateur faisant le lien entre les composants à lire et modifier
@callback(
    [Output('title-map', 'children'), Output('map-iframe', 'srcDoc'), Output('description1-map', 'children')],
    [Input('année-dropdown-map', 'value'), Input('filiere-dropdown-map', 'value')]
)
def update_map(selected_year, selected_filière):
    # Filtrer les données pour l'année sélectionnée et la filière
    filtered_data = df[df['Année'] == selected_year]
    
    # Regrouper par année et sommer pour la filière sélectionnée
    data = filtered_data.groupby('Code département')[selected_filière].sum().reset_index(name='Energie')

    # Update de la map
    coords = (46.603354, 1.888334)
    folium_map = folium.Map(location=coords, tiles='OpenStreetMap', zoom_start=6)
    
    folium.Choropleth(
        geo_data='src/pages/departements.geojson',
        name='choropleth',
        data=data,
        columns=['Code département', 'Energie'],
        key_on='feature.properties.code',
        fill_color='YlGn',
        fill_opacity=0.7,
        line_opacity=0.2,
        legend_name=f'{selected_filière} (MWh)'
    ).add_to(folium_map)

    with open('src/pages/departements.geojson', 'r', encoding='utf-8') as f:
        geojson_data = json.load(f)

    for feature in geojson_data['features']:
        dept_code = feature['properties']['code']  # code du département
        dept_name = feature['properties']['nom']   # nom du département

        dept_code = dept_code.zfill(2)

        # Récupérer la production d'énergie pour ce département
        energie = data[data['Code département'].astype(str).str.zfill(2) == dept_code]['Energie'].values
        energie = energie[0] if len(energie) > 0 else 0


        # Ajouter un GeoJson pour chaque département avec un Tooltip
        folium.GeoJson(
            feature,
            style_function=lambda x: {

                'weight': 0,
                'fillOpacity': 0,
            },
            tooltip=folium.Tooltip(f"{dept_name}: {energie} MWh", sticky=True)  # Affiche le nom et l'énergie
        ).add_to(folium_map)


    # Update du titre et de la description
    title = f"Carte de la production d'énergie {filières_dict_text[selected_filière]} en {selected_year} en France chez Enedis"
    description = f"Cette carte montre la production d'énergie {filières_dict_text[selected_filière]} en {selected_year} en fonction des départements de France chez Enedis."

    return title, folium_map._repr_html_(), description
