from dash import dcc, html
import plotly.graph_objects as go

from src.data import number, totals


def histogram(limit, step):
    """Chaque classe inclut sa borne basse et exclut sa borne haute."""
    inside = totals[(totals >= 0) & (totals < limit)]
    counts = (inside // step).value_counts().reindex(range(limit // step), fill_value=0)
    bins = range(0, limit, step)
    fig = go.Figure(go.Bar(
        x=[left + step / 2 for left in bins], y=counts.tolist(), width=step * 0.94,
        marker_color="#007e79", text=[f"[{x} – {x + step}[" for x in bins],
        textposition="none", hovertemplate="%{text} MWh<br>%{y:,} observations<extra></extra>",
    ))
    fig.update_layout(
        template="plotly_white", separators=", ", margin=dict(t=15, b=55, l=75, r=22),
        font=dict(family="Arial", color="#455e74", size=12),
        xaxis=dict(range=[0, limit], title="Production annuelle (MWh)", fixedrange=True),
        yaxis=dict(title="Observations", gridcolor="#e2ecef", fixedrange=True),
    )
    return fig


def panel(limit, step):
    included = int((totals < limit).sum())
    return html.Div([
        html.H3(f"Moins de {number(limit)} MWh"),
        html.P(f"{number(included)} observations · classes de {step} MWh"),
        dcc.Graph(figure=histogram(limit, step), config={"displayModeBar": False},
                  style={"height": "300px"}),
    ])


layout = html.Section([
    html.H2("Distribution des volumes de production"),
    html.P("Chaque observation regroupe une commune, une année et un domaine de tension. "
           "Elle peut correspondre à plusieurs sites.", className="intro"),
    html.Div([panel(2000, 20), panel(500, 5)], className="histograms"),
    html.P(f"Les deux graphiques utilisent les mêmes {number(len(totals))} observations de 2011 à 2023. "
           "Le deuxième graphique détaille les volumes inférieurs à 500 MWh. Les volumes supérieurs ou égaux "
           "à la limite indiquée sont exclus de chaque graphique.", className="note"),
])
