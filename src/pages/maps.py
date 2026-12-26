import json
from bisect import bisect_right

import folium
from dash import Input, Output, callback, dcc, html

from src.data import GEOJSON, SOURCES, YEARS, departments, number

BOUNDARIES = json.loads(GEOJSON.read_text(encoding="utf-8"))
# Des seuils identiques pour comparer les années et les filières (en MWh).
THRESHOLDS = [10_000, 50_000, 100_000, 250_000, 500_000]
COLORS = ["#d9f3eb", "#a4e1d1", "#59c4b8", "#209991", "#126679", "#143450"]
LEGEND = ["]0, 10[", "[10, 50[", "[50, 100[", "[100, 250[", "[250, 500[", "500 et plus"]
ZERO, MISSING = "#ffffff", "#d0d5df"


def map_data(year, source):
    values = departments.loc[year, source].to_dict()
    features = []
    # Les géométries restent partagées. Chaque requête crée ses propres propriétés.
    for feature in BOUNDARIES["features"]:
        props = feature["properties"].copy()
        value = values.get(props["code"].zfill(2))
        if value is None:
            props.update(color=MISSING, production="Données absentes")
        else:
            color = ZERO if value == 0 else COLORS[bisect_right(THRESHOLDS, value)]
            props.update(color=color, production=f"{number(value, 2)} MWh")
        features.append({**feature, "properties": props})
    return {"type": "FeatureCollection", "features": features}


def legend():
    items = list(zip(COLORS, LEGEND)) + [(ZERO, "Zéro"), (MISSING, "Données absentes")]
    return html.Aside([
        html.H3("Production (GWh)"),
        *[html.Div([html.I(style={"backgroundColor": color}), label], className="key")
          for color, label in items],
        html.P("Survolez un département pour lire sa production en MWh."),
    ])


layout = html.Section([
    html.Div([
        html.Div([html.H2("Production par département"),
                  html.P("La même échelle s’applique à toutes les sélections.", className="intro")]),
        html.Div([html.Label("Année", htmlFor="annee-map"),
                  dcc.Dropdown(YEARS, YEARS[-1], id="annee-map", clearable=False)], className="short"),
        html.Div([html.Label("Filière", htmlFor="source-map"),
                  dcc.Dropdown(SOURCES, SOURCES[0], id="source-map", clearable=False)]),
    ], className="toolbar"),
    html.Div([html.Iframe(id="map-iframe", title="Production électrique par département"),
              legend()], className="split"),
    html.P("Contours départementaux métropolitains. Les zones grises n’ont aucune observation "
           "dans l’extrait pour l’année choisie. 1 GWh correspond à 1 000 MWh.",
           className="note"),
])


@callback(Output("map-iframe", "srcDoc"), Input("annee-map", "value"), Input("source-map", "value"))
def update_map(year, source):
    m = folium.Map(tiles=None, zoom_snap=0.1, scroll_wheel_zoom=False)
    m.default_js = [("leaflet", "/assets/vendor/leaflet/leaflet.js")]
    m.default_css = [("leaflet_css", "/assets/vendor/leaflet/leaflet.css")]
    m.get_root().header.add_child(folium.Element(
        "<style>.leaflet-container{background:#f3f8fa !important}</style>"
    ))
    layer = folium.GeoJson(
        map_data(year, source),
        style_function=lambda f: dict(fillColor=f["properties"]["color"], fillOpacity=1,
                                      color="#90a5b4", weight=0.7),
        highlight_function=lambda f: dict(color="#ec771e", weight=2),
        tooltip=folium.GeoJsonTooltip(fields=["nom", "production"], labels=False),
    ).add_to(m)
    m.fit_bounds(layer.get_bounds(), padding=(10, 10))
    return m.get_root().render()
