from dash import Input, Output, callback, dcc, html
import plotly.graph_objects as go

from src.data import REGIONS, YEARS, number, regions

COLORS = dict(zip(REGIONS, [
    "#a890c6", "#d4a557", "#ac786f", "#83a9bf", "#3466a0", "#008780",
    "#825c96", "#50b6ad", "#e78655", "#e9b945", "#556877", "#d77b91",
], strict=True))

layout = html.Section([
    html.H2("Part de chaque région dans la production"),
    html.P("Toutes filières confondues, sur les communes retenues.", className="intro"),
    html.Div(dcc.Slider(
        min=YEARS[0], max=YEARS[-1], step=1, value=YEARS[-1],
        marks={year: str(year) for year in YEARS[::2]}, id="annee-regions",
        allow_direct_input=False,
    ), className="year-slider"),
    html.Div([
        html.Div([
            dcc.Graph(id="graphique2", config={"displayModeBar": False}, responsive=True),
            html.Div(id="legende-regions"),
        ], className="pie"),
        html.Aside(id="bilan-regions"),
    ], className="split"),
])


@callback(Output("graphique2", "figure"), Output("bilan-regions", "children"),
          Output("legende-regions", "children"), Input("annee-regions", "value"))
def update_graph(year):
    data = regions.loc[year].sort_values(ascending=False)
    total = data.sum()
    fig = go.Figure(go.Pie(
        labels=[REGIONS[i] for i in data.index], values=(data / 1_000_000).tolist(),
        marker=dict(colors=[COLORS[i] for i in data.index], line_width=2, line_color="white"),
        hole=0.52, sort=False, direction="clockwise", texttemplate="%{percent:.1%}", textposition="inside",
        textfont=dict(color="white", size=13),
        hovertemplate="%{label}<br>%{value:.2f} TWh · %{percent}<extra></extra>",
    ))
    fig.update_layout(
        template="plotly_white", separators=", ", margin=dict(l=5, r=5, t=10, b=10),
        font=dict(family="Arial", color="#455e74", size=13),
        showlegend=False,
        annotations=[dict(text=str(year), x=0.5, y=0.5, showarrow=False,
                          font_size=25, font_color="#18344d")],
    )
    summary = [
        html.H3(f"Bilan {year}"), html.Span("Production des 12 régions"),
        html.Strong(f"{number(total / 1_000_000, 2)} TWh"), html.Span("Région en tête"),
        html.B(REGIONS[data.index[0]]), html.Span("Part de cette région"),
        html.B(f"{number(100 * data.iloc[0] / total, 1)} %"),
        html.Span("Part des trois premières régions"),
        html.B(f"{number(100 * data.iloc[:3].sum() / total, 1)} %"),
    ]
    legend = [
        html.Div([
            html.I(style={"backgroundColor": COLORS[i]}), html.Span(REGIONS[i]),
            html.B(f"{number(100 * value / total, 1)} %"),
        ], className="region-row")
        for i, value in data.items()
    ]
    return fig, summary, legend
