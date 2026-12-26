from dash import Input, Output, callback, dcc, html
import plotly.graph_objects as go

from src.data import SOURCES, YEARS, annual, number

layout = html.Section([
    html.Div([
        html.Div([html.H2("Évolution de la production annuelle"),
                  html.P("Total annuel des communes retenues pour la filière choisie.", className="intro")]),
        html.Div([html.Label("Filière", htmlFor="source"),
                  dcc.Dropdown(SOURCES, SOURCES[0], id="source", clearable=False)]),
    ], className="toolbar"),
    html.Div([
        dcc.Graph(id="graphique1", config={"displayModeBar": False}, responsive=True),
        html.Aside(id="bilan-filiere"),
    ], className="split"),
    html.P("Les volumes dépendent du périmètre des données disponibles chaque année. "
           "1 TWh correspond à un million de MWh.", className="note"),
])


@callback(Output("graphique1", "figure"), Output("bilan-filiere", "children"),
          Input("source", "value"))
def update_graph(source):
    values = annual[source] / 1_000_000
    start, end = values.iloc[0], values.iloc[-1]
    fig = go.Figure(go.Scatter(
        x=YEARS, y=values.tolist(), mode="lines+markers",
        line=dict(color="#007e79", width=3), marker=dict(size=8, line_width=1.5, line_color="white"),
        fill="tozeroy", fillcolor="rgba(0,148,131,0.10)",
        hovertemplate="%{x}<br>%{y:.3f} TWh<extra></extra>",
    ))
    fig.update_layout(
        template="plotly_white", separators=", ", margin=dict(t=25, b=42, l=62, r=16),
        font=dict(family="Arial", color="#455e74", size=13),
        xaxis=dict(tickmode="linear", dtick=1, showgrid=False, fixedrange=True,
                   range=[YEARS[0] - 0.18, YEARS[-1] + 0.18], ticklabelstandoff=6),
        yaxis=dict(title="Production (TWh)", rangemode="tozero", fixedrange=True,
                   gridcolor="#e2ecef", zerolinecolor="#cadce0"),
    )
    summary = [
        html.H3(source), html.Span(f"Production en {YEARS[-1]}"),
        html.Strong(f"{number(end, 2)} TWh"),
        html.Span(f"Production en {YEARS[0]}"), html.B(f"{number(start, 2)} TWh"),
        html.Span("Année du maximum"), html.B(str(values.idxmax())),
    ]
    if start > 0:
        summary += [html.Span("Rapport entre les deux années"),
                    html.B(f"× {number(end / start, 1)}")]
    return fig, summary
