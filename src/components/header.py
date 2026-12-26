from dash import html

from src.data import YEARS


def Header(title):
    return html.Header(html.Div([
        html.Div([html.Div("DONNÉES ENEDIS", className="eyebrow"), html.H1(title)]),
        html.Div(f"{YEARS[0]} – {YEARS[-1]}", className="period"),
    ], className="head-inner"))
