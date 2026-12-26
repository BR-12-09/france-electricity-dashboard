from dash import dcc

from src.pages import accueil, graphe1, graphe2, histogramme, maps


def Navbar():
    pages = [
        ("Accueil", accueil), ("Filières", graphe1), ("Régions", graphe2),
        ("Départements", maps), ("Distribution", histogramme),
    ]
    return dcc.Tabs([
        dcc.Tab(label=title, children=page.layout, className="nav-item",
                selected_className="active")
        for title, page in pages
    ], mobile_breakpoint=640)
